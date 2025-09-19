import json
import os
from openai import OpenAI
from dotenv import load_dotenv

def validate_data(data_to_validate):
    data_string = json.dumps(data_to_validate, ensure_ascii=False, indent=2)
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return False, "API ключ не знайдено"

    client = OpenAI(api_key=api_key)
    validation_prompt = f"""
    Ти - прискіпливий контролер технічної документації (ВТК). Проаналізуй цей JSON на логічну консистентність. Перевір: 1. Чи є заголовок? 2. Чи логічна послідовність кроків? 3. Чи всі згадані компоненти мають сенс? Дай відповідь у форматі JSON з полями "isValid" (true/false) та "comments" (коментар українською). JSON для аналізу: {data_string}
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": validation_prompt}],
            response_format={"type": "json_object"}
        )
        result = json.loads(response.choices[0].message.content)
        return result.get("isValid", False), result.get("comments", "")
    except Exception as e:
        return False, str(e)