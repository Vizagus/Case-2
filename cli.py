import argparse
from core import add_task, list_tasks, complete_task
from storage import load_tasks, save_tasks
from errors import InvalidTaskIndex, EmptyTaskText

def main():
    parser = argparse.ArgumentParser(description="CLI для управления списком дел")
    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")

    # Команда добавления задачи
    add_parser = subparsers.add_parser("add", help="Добавить новую задачу")
    add_parser.add_argument("task", help="Текст задачи")


    # Команда просмотра задач
    list_parser = subparsers.add_parser("list", help="Показать все задачи")

    # Команда отметки выполненной задачи
    complete_parser = subparsers.add_parser("complete", help="Отметить задачу выполненной")
    complete_parser.add_argument("index", type=int, help="Номер задачи для отметки")

    args = parser.parse_args()

    try:
        tasks = load_tasks()

        if args.command == "add":
            if not args.task.strip():
                raise EmptyTaskText("Текст задачи не может быть пустым")
            add_task(tasks, args.task)
            save_tasks(tasks)
            print("✓ Задача добавлена!")

        elif args.command == "list":
            list_tasks(tasks)

        elif args.command == "complete":
            complete_task(tasks, args.index)
            save_tasks(tasks)
            print(f"✓ Задача #{args.index} отмечена выполненной!")

    except (InvalidTaskIndex, EmptyTaskText) as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")

if __name__ == "__main__":
    main()
