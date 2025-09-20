import redis
import json
import time

def create_task(task_id, raw_text, image_paths, metadata):
    """
    Створює нове завдання з метаданими документа
    """
    print(f"=== ОРКЕСТРАТОР: Створюю професійне завдання {task_id} ===")

    task_data = {
        "taskId": task_id,
        "raw_text": raw_text,
        "image_paths": image_paths if isinstance(image_paths, list) else [image_paths] if image_paths else [],
        "metadata": metadata,
        "timestamp": time.time(),
        "status": "processing"
    }

    # Підключаємося до Redis
    try:
        r = redis.Redis(host='localhost', port=6379, decode_responses=True)
        r.ping()
        
        # Відправляємо завдання в чергу
        r.lpush('text_processing_queue', json.dumps(task_data))
        
        print(f"✅ Завдання {task_id} відправлено на обробку")
        print(f"📄 Документ: {metadata.get('document_code')} - {metadata.get('product_name')}")
        print(f"👤 Розробник: {metadata.get('developer')}")
        print(f"🖼️ Зображень: {len(task_data['image_paths'])}")
        
    except redis.exceptions.ConnectionError:
        print("❌ Не вдалося підключитися до Redis. Переконайтеся, що docker-compose запущено.")
        raise
    except Exception as e:
        print(f"❌ Помилка оркестратора: {e}")
        raise

# Стара функція для зворотної сумісності
def create_test_task():
    """
    Створює тестове завдання (стара версія)
    """
    test_metadata = {
        "product_name": "Тестовий виріб",
        "product_code": "[TEST]",
        "document_code": "ТІ-TEST-001",
        "developer": "Тестувальник",
        "checker": "Перевіряльник",
        "creation_date": time.strftime("%Y-%m-%d")
    }
    
    create_task(
        task_id="test_001",
        raw_text="Тестова інструкція для перевірки системи",
        image_paths=[],
        metadata=test_metadata
    )

if __name__ == "__main__":
    create_test_task()