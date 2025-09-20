import json
import hashlib
import os

def get_cache_key(text):
    """Створює ключ кешу з тексту"""
    return hashlib.md5(text.encode()).hexdigest()

def save_to_cache(key, data):
    """Зберігає результат в кеш"""
    cache_dir = "cache"
    os.makedirs(cache_dir, exist_ok=True)
    
    with open(f"{cache_dir}/{key}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_from_cache(key):
    """Завантажує з кешу"""
    cache_file = f"cache/{key}.json"
    if os.path.exists(cache_file):
        with open(cache_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return None