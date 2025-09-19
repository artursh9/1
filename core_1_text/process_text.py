import os
import json
from openai import OpenAI
from dotenv import load_dotenv

def process_text(raw_text):
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("Помилка: Не знайдено ключ OPENAI_API_KEY.")
        return {"error": "API key not found"}

    client = OpenAI(api_key=api_key)

    system_prompt = """
    Ти - помічник для структурування технічної документації (ТІ). 
    Твоє завдання - перетворити сирий, короткий текст на деталізовану JSON-структуру згідно з прикладом нижче. Дотримуйся стилю та структури прикладу.

    ### ІДЕАЛЬНИЙ ПРИКЛАД
    # Вхідний текст: "Підготувати бум та директори для антени. Відрізати 2 заготовки по 545мм і одну 150мм від профілю 15x15мм [881]. Нарізати директори з трубки 8x6мм [882] згідно таблиці 3."
    # Ідеальний вихідний JSON:
    {
        "documentTitle": "Технологічна інструкція з виготовлення Антени",
        "content": [
            { "type": "section", "title": "2.1 Підготовка бума та директорів", "level": 2, "children": [
                { "type": "paragraph", "stepId": "2.1.1", "text": "Відрізати пилою торцювальною дві заготовки по 545 мм та одну заготовку 150 мм (бум) від Профіля квадратного алюмінієвого 15x15 мм [881]." },
                { "type": "paragraph", "stepId": "2.1.2", "text": "Нарізати пилою торцювальною відрізки трубок для «директорів» з «Трубка алюм 8*6 мм [882]» згідно з таблицею 3." }
            ]}
        ]
    }
    ### КІНЕЦЬ ПРИКЛАДУ

    Тепер, будь ласка, оброби наступний сирий текст:
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": raw_text}
            ],
            response_format={"type": "json_object"}
        )

        structured_data_str = response.choices[0].message.content
        structured_data_json = json.loads(structured_data_str)
        return structured_data_json
    except Exception as e:
        print(f"Помилка під час запиту до OpenAI: {e}")
        return {"error": str(e)}