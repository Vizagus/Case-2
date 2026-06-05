from errors import InvalidTaskIndex

def add_task(tasks, task_text):
    """Добавить новую задачу в список"""
    tasks.append({"task": task_text.strip(), "completed": False})

def list_tasks(tasks):
    """Вывести список всех задач с нумерацией и статусом"""
    if not tasks:
        print("Список задач пуст")
        return

    print("\n=== ВАШИ ЗАДАЧИ ===")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["completed"] else "○"
        print(f"{i}. [{status}] {task['task']}")
    print("=" * 20)

def complete_task(tasks, index):
    """Отметить задачу с указанным номером как выполненную"""
    if index < 1 or index > len(tasks):
        raise InvalidTaskIndex(f"Задача с номером {index} не существует. Доступно задач: {len(tasks)}")
    tasks[index - 1]["completed"] = True
