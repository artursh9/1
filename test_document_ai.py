#!/usr/bin/env python3
"""
Тестовий скрипт для перевірки роботи Google Document AI
"""

from core_2_visual.analyze_image import analyze_image
import os

def test_document_ai():
    print("🧪 ТЕСТУВАННЯ GOOGLE DOCUMENT AI")
    print("=" * 50)
    
    # Перевіряємо наявність необхідних змінних оточення
    required_env_vars = [
        "GOOGLE_CLOUD_PROJECT_ID",
        "DOCUMENT_AI_PROCESSOR_ID", 
        "GOOGLE_APPLICATION_CREDENTIALS"
    ]
    
    missing_vars = []
    for var in required_env_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Відсутні змінні оточення: {', '.join(missing_vars)}")
        print("Додайте їх в .env файл")
        return False
    
    # Перевіряємо файл credentials
    creds_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not os.path.exists(creds_path):
        print(f"❌ Файл credentials не знайдено: {creds_path}")
        return False
    
    print("✅ Всі налаштування на місці")
    
    # Тестуємо на тестовому зображенні
    test_image_path = "data/test_image.jpg"
    
    if not os.path.exists(test_image_path):
        print(f"⚠️ Тестове зображення не знайдено: {test_image_path}")
        print("Створіть папку 'data' та додайте туди тестове зображення")
        return False
    
    print(f"🔍 Тестую на файлі: {test_image_path}")
    
    # Виконуємо аналіз
    result = analyze_image(
        image_path=test_image_path,
        text_context="Тестова технологічна інструкція з обробки металу"
    )
    
    print("\n📊 РЕЗУЛЬТАТИ ТЕСТУВАННЯ:")
    print("-" * 30)
    
    if result.get("extractedData"):
        extracted = result["extractedData"]
        if extracted.get("text"):
            print(f"✅ OCR текст ({len(extracted['text'])} символів):")
            print(f"   '{extracted['text'][:100]}...'")
        else:
            print("⚠️ OCR текст не знайдено")
            
        if extracted.get("tables"):
            print(f"✅ Таблиці: {len(extracted['tables'])} шт")
        else:
            print("ℹ️ Таблиці не знайдено")
    else:
        print("❌ OCR не спрацював")
    
    if result.get("semanticDescription"):
        print(f"✅ Семантичний аналіз:")
        print(f"   {result['semanticDescription'][:200]}...")
    else:
        print("❌ Семантичний аналіз не спрацював")
    
    return True

if __name__ == "__main__":
    success = test_document_ai()
    if success:
        print("\n🎉 Document AI готовий до роботи!")
    else:
        print("\n💥 Потрібно виправити налаштування")