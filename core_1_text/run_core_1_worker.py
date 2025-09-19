import redis
import json
import logging
import time # Додаємо бібліотеку часу
from utils.logger_config import setup_logging
from process_text import process_text

setup_logging()
log = logging.getLogger("Core-1-Worker")

# НОВИЙ БЛОК: Чекаємо, поки Redis буде готовий
while True:
    try:
        r = redis.Redis(host='redis', decode_responses=True)
        r.ping()
        log.info("Успішно підключено до Redis.")
        break # Виходимо з циклу, якщо підключення успішне
    except redis.exceptions.ConnectionError:
        log.warning("Не вдалося підключитися до Redis, повторна спроба через 3 секунди...")
        time.sleep(3)

log.info("Воркер Ядра 1 (Текст) запущено, чекаю на завдання...")

while True:
    try:
        task_json = r.brpop('text_processing_queue')[1]
        task_data = json.loads(task_json)
        task_id = task_data.get('taskId', 'без ID')
        
        log.info(f"Отримав завдання {task_id}")
        processed_json = process_text(task_data['raw_text']) 
        
        result_data = processed_json
        result_data['image_path'] = task_data.get('image_path')
        result_data['taskId'] = task_id
        
        r.lpush('validation_queue', json.dumps(result_data))
        log.info(f"Завдання {task_id} оброблено, відправлено на валідацію.")
    except Exception as e:
        log.error(f"Помилка в Ядрі 1: {e}")