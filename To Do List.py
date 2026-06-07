my_tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter Task: ")
        my_tasks.append(task)
        print("Task added Successfully")

    elif choice == "2":
        if len(my_tasks) == 0:
            print("No tasks available.")
        else:
            for i, task in enumerate(my_tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        task = input("Enter task to delete: ")

        if task in my_tasks:
            my_tasks.remove(task)
            print("Task deleted!")
        else:
            print("Task not found.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
