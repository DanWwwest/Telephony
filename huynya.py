tasks = []

def show_tasks():
    if not tasks:
        print("Список задач пуст.")
    else:
        print("\nТвои задачи:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    print()

while True:
    print("1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Удалить задачу")
    print("4. Выйти")

    choice = input("Выбери действие: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        task = input("Введите новую задачу: ")
        tasks.append(task)
        print("Задача добавлена!\n")
    elif choice == "3":
        show_tasks()
        try:
            num = int(input("Введите номер задачи для удаления: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Удалена задача: {removed}\n")
            else:
                print("Неверный номер.\n")
        except ValueError:
            print("Введите число!\n")
    elif choice == "4":
        print("Пока!")
        break
    else:
        print("Неверный выбор.\n")