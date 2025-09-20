import json
import os
from openai import OpenAI
from dotenv import load_dotenv

def validate_data(data_to_validate):
    """
    Спрощена валідація - приймає майже все
    """
    # Базові перевірки
    if not data_to_validate.get("documentTitle"):
        return False, "Відсутній заголовок документа"
    
    if not data_to_validate.get("content"):
        return False, "Відсутній контент документа"
    
    # Якщо є заголовок і контент - приймаємо
    print("✅ Валідація пройшла успішно")
    return True, "Документ валідний"