from storage import save_tasks, load_tasks

tasks = load_tasks()

while True:
    print("\n===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark as Completed")
    print("5. Exit")

    choice = input("Enter your choice: ")
            
    if choice == "1":
        task = input("Enter task: ")

        tasks.append({
                "name": task,
                "completed":False
            })
        
        save_tasks(tasks)
        print("Task added successfully!")

    elif choice == "2":
        if not tasks:
            print("No tasks available!")
        else:
            for i, task in enumerate(tasks):
                status = "Completed" if task["completed"] else "Pending"
                print(i + 1, task["name"], "-", status)

    elif choice == "3":
        if tasks:
            for i, task in enumerate(tasks):
                print(i + 1, task["name"])

            try:
                number = int(input("Enter task number to delete: "))
            except ValueError:
                 print("Please enter a valid number!")
                 continue

            if 1 <= number <= len(tasks):
                save_tasks(tasks)
                print("Task deleted successfully!")
            else:
                print("Invalid task number!")
        else:
            print("No tasks available!")

    elif choice == "4":
        if tasks:
            for i, task in enumerate(tasks):
                print(i + 1, task["name"])

            try:
                number = int(input("Enter task number to complete: "))
            except ValueError:
                print("Please enter a valid number!")
                continue

            if 1 <= number <= len(tasks):
                save_tasks(tasks) 
                print("Task completed!")
            else:
                print("Invalid task number!")
        else:
            print("No tasks available!")

    elif choice == "5":
        print("Thank you for using To-Do List Manager!")
        break

    else:
        print("Invalid choice! Try again.")