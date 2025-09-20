import os
import base64
from openai import OpenAI
from dotenv import load_dotenv
from google_ocr import extract_text_from_image, extract_text_from_pdf

def analyze_image(image_path, text_context):
    """
    Повна обробка зображення/PDF:
    1. Точне вилучення тексту через Google Document AI (OCR)
    2. Семантичний аналіз через GPT-4 Vision (VLM)
    """
    print(f"🔍 Аналізую файл: {image_path}")
    
    if not image_path or not os.path.exists(image_path):
        print("❌ Файл не знайдено")
        return {"extractedData": None, "semanticDescription": "Файл не знайдено"}
    
    # --- ЧАСТИНА A: ТОЧНЕ ВИЛУЧЕННЯ ТЕКСТУ (OCR) ---
    extracted_data = None
    file_extension = os.path.splitext(image_path)[1].lower()
    
    if file_extension == '.pdf':
        print("📄 Обробляю PDF через Document AI...")
        extracted_data = extract_text_from_pdf(image_path)
    elif file_extension in ['.jpg', '.jpeg', '.png', '.tiff']:
        print("🖼️ Обробляю зображення через Document AI...")
        extracted_data = extract_text_from_image(image_path)
    else:
        print(f"⚠️ Непідтримуваний формат файлу: {file_extension}")
        extracted_data = {"text": "Непідтримуваний формат", "tables": []}
    
    # --- ЧАСТИНА B: СЕМАНТИЧНИЙ АНАЛІЗ (VLM) ---
    semantic_description = None
    
    # Тільки для зображень (не PDF) робимо візуальний аналіз
    if file_extension in ['.jpg', '.jpeg', '.png'] and extracted_data:
        semantic_description = analyze_image_semantically(image_path, text_context, extracted_data.get("text", ""))
    
    return {
        "extractedData": extracted_data,
        "semanticDescription": semantic_description,
        "fileType": file_extension
    }

def analyze_image_semantically(image_path, text_context, extracted_text):
    """
    Семантичний аналіз зображення через GPT-4 Vision
    """
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ Не знайдено ключ OPENAI_API_KEY")
        return "API ключ відсутній"
    
    try:
        # Конвертуємо зображення в base64
        with open(image_path, "rb") as image_file:
            base64_image = base64.b64encode(image_file.read()).decode('utf-8')
        
        client = OpenAI(api_key=api_key)
        
        # Створюємо контекстний промпт
        prompt_text = f"""
Ти - експерт з технічної документації. Проаналізуй це зображення в контексті технологічної інструкції.

КОНТЕКСТ ДОКУМЕНТА: {text_context}

ТЕКСТ З ЗОБРАЖЕННЯ (OCR): {extracted_text[:500]}...

ЗАВДАННЯ:
1. Опиши, що конкретно показано на зображенні (обладнання, процес, деталі)
2. Визнач, до якого етапу інструкції це фото найкраще підходить
3. Поясни, як це зображення доповнює текстову інструкцію
4. Чи є на фото важливі деталі безпеки або специфічні налаштування?

Відповідь має бути професійною, короткою (2-3 речення) та технічно точною.
        """
        
        print("🧠 Відправляю на семантичний аналіз до GPT-4 Vision...")
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt_text},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"},
                        },
                    ],
                }
            ],
            max_tokens=400,
            temperature=0.3  # Менше креативності, більше точності
        )
        
        semantic_result = response.choices[0].message.content
        print("✅ Семантичний аналіз завершено")
        return semantic_result
        
    except Exception as e:
        print(f"❌ Помилка семантичного аналізу: {e}")
        return f"Помилка аналізу: {str(e)}"

def process_multiple_images(image_paths, text_context):
    """
    Обробляє кілька зображень одночасно
    """
    results = []
    for image_path in image_paths:
        result = analyze_image(image_path, text_context)
        results.append({
            "path": image_path,
            "analysis": result
        })
    return results