import os
import base64
from openai import OpenAI
from dotenv import load_dotenv
# Ми тимчасово не будемо використовувати unstructured для OCR, тому цей рядок не потрібен
# from unstructured.partition.image import partition_image

def analyze_image(image_path, text_context):
    print("--- Ядро 2 (Візуал) запущено ---")

    # --- Частина А: Вилучення тексту (OCR) ---
    # Ми тимчасово пропускаємо цей крок, щоб уникнути помилки з Tesseract
    print("Крок вилучення тексту (OCR) тимчасово пропущено.")
    extracted_text = "OCR тимчасово вимкнено"

    # --- Частина Б: Семантичний аналіз (VLM) ---
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Помилка: Не знайдено ключ OPENAI_API_KEY.")
        return {"extractedData": extracted_text, "semanticDescription": None}

    # Конвертуємо зображення в формат, зрозумілий для API
    try:
        with open(image_path, "rb") as image_file:
            base64_image = base64.b64encode(image_file.read()).decode('utf-8')
    except FileNotFoundError:
        print(f"ПОМИЛКА в Ядрі 2: Не вдалося знайти файл зображення за шляхом: {image_path}")
        return {"extractedData": extracted_text, "semanticDescription": "Файл зображення не знайдено"}


    client = OpenAI(api_key=api_key)

    prompt_text = f"""
    Це зображення з технічної інструкції. 
    Ось текстовий контекст: "{text_context}"

    Твоє завдання:
    1. Коротко опиши, що відбувається на зображенні.
    2. Визнач, до якого етапу інструкції це фото найбільше пасує.
    """

    print("Відправляю запит на аналіз зображення до нової моделі OpenAI...")
    try:
        response = client.chat.completions.create(
            # ВИПРАВЛЕНО: Використовуємо нову, актуальну модель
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
            max_tokens=300,
        )
        semantic_description = response.choices[0].message.content
        print("Семантичний опис отримано.")
    except Exception as e:
        print(f"Помилка при аналізі зображення: {e}")
        semantic_description = None

    return {
        "extractedData": extracted_text,
        "semanticDescription": semantic_description
    }