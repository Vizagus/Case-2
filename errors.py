class TaskError(Exception):
    """Базовый класс ошибок для задач"""
    pass

class InvalidTaskIndex(TaskError):
    """Ошибка: неверный номер задачи"""
    pass

class EmptyTaskText(TaskError):
    """Ошибка: пустой текст задачи"""
    pass
