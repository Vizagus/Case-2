import json
import os

TODO_FILE = "tasks.json"

def load_tasks():
    """Загрузить задачи из файла JSON"""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Сохранить задачи в файл JSON"""
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
