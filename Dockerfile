# Використовуємо офіційний, легкий образ Python
FROM python:3.11-slim

# Встановлюємо робочу директорію всередині контейнера
WORKDIR /app

# Копіюємо наш "список покупок" і встановлюємо всі інструменти
COPY requirements.txt .
RUN python3 -m pip install -r requirements.txt

# Копіюємо весь інший код нашого проєкту
COPY . .