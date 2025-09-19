import redis
import json
import logging
import time # Додаємо бібліотеку часу
from utils.logger_config import setup_logging
from validate_data import validate_data

setup_logging()
log = logging.getLogger("Core-4-Validator")

# НОВИЙ БЛОК: Чекаємо, поки Redis буде готовий
while True:
    try:
        r = redis.Redis(host='redis', decode_responses=True)
        r.ping()
        log.info("Успішно підключено до Redis.")
        break
    except redis.exceptions.ConnectionError:
        log.warning("Не вдалося підключитися до Redis, повторна спроба через 3 секунди...")
        time.sleep(3)

log.info("Воркер Ядра 4 (Валідатор) запущено, чекаю на завдання...")

while True:
    # ... (решта коду залишається без змін) ...
    try:
        task_json = r.brpop('validation_queue')[1]
        task_data = json.loads(task_json)
        task_id = task_data.get('taskId', 'без ID')
        
        log.info(f"Отримав завдання {task_id} на валідацію.")
        is_valid, comments = validate_data(task_data) 
        
        if is_valid:
            log.info(f"Валідація для {task_id} успішна. Відправляю на форматування.")
            r.lpush('formatting_queue', json.dumps(task_data))
        else:
            log.warning(f"Валідація для {task_id} провалена. Коментар: {comments}")
    except Exception as e:
        log.error(f"Помилка в Ядрі 4: {e}")