import redis
import json
import logging
import time
from utils.logger_config import setup_logging
from analyze_image import analyze_image

setup_logging()
log = logging.getLogger("Core-2-Visual")

# Чекаємо Redis
while True:
    try:
        r = redis.Redis(host='redis', decode_responses=True)
        r.ping()
        log.info("Успішно підключено до Redis.")
        break
    except redis.exceptions.ConnectionError:
        log.warning("Не вдалося підключитися до Redis, повторна спроба через 3 секунди...")
        time.sleep(3)

log.info("Воркер Ядра 2 (Візуал) запущено, чекаю на завдання...")

while True:
    try:
        task_json = r.brpop('image_processing_queue')[1]
        task_data = json.loads(task_json)
        task_id = task_data.get('taskId', 'без ID')
        
        log.info(f"Отримав завдання {task_id} для аналізу зображення")
        
        # Аналізуємо зображення якщо воно є
        if task_data.get('image_path'):
            image_analysis = analyze_image(
                task_data['image_path'], 
                task_data.get('raw_text', '')
            )
            task_data['image_analysis'] = image_analysis
            log.info(f"Зображення для {task_id} проаналізовано")
        else:
            log.info(f"Зображення відсутнє для {task_id}, пропускаю аналіз")
        
        # Відправляємо на валідацію
        r.lpush('validation_queue', json.dumps(task_data))
        log.info(f"Завдання {task_id} відправлено на валідацію")
        
    except Exception as e:
        log.error(f"Помилка в Ядрі 2: {e}")