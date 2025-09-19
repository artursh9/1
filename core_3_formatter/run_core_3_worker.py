import redis
import json
import logging
import time # Додаємо бібліотеку часу
from utils.logger_config import setup_logging
from format_document import format_document

setup_logging()
log = logging.getLogger("Core-3-Formatter")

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

log.info("Воркер Ядра 3 (Форматувальник) запущено, чекаю на завдання...")

while True:
    # ... (решта коду залишається без змін) ...
    try:
        task_json = r.brpop('formatting_queue')[1]
        task_data = json.loads(task_json)
        task_id = task_data.get('taskId', 'без ID')
        
        log.info(f"Отримав завдання {task_id} на форматування.")
        format_document(task_data)
    except Exception as e:
        log.error(f"Помилка в Ядрі 3: {e}")