import redis
import json
import time

# ОНОВЛЕНО: функція тепер приймає аргументи від веб-інтерфейсу
def create_task(task_id, raw_text, image_path):
    print(f"=== ОРКЕСТРАТОР: Створюю завдання {task_id} ===")

    task_data = {
        "taskId": task_id,
        "raw_text": raw_text,
        "image_path": image_path
    }

    # Використовуємо 'localhost', бо цей скрипт викликається з Streamlit,
    # який працює на вашому комп'ютері, а не в Docker.
    r = redis.Redis(host='localhost', decode_responses=True)
    r.lpush('text_processing_queue', json.dumps(task_data))

    print(f"Завдання {task_data['taskId']} відправлено на обробку в Ядро 1.")