print("MY DAILY PLANNER")
print("Enter your tasks for the day:")
tasks = [
    {
        "task": "Revise Python",
        "status": "Pending"
    },
    {
        "task": "Practise DSA",
        "status": "Completed"
    }
]
def add_task():
    new_task = input("Enter the task: ").strip().lower()
    tasks.append({"task": new_task, "status": "Pending"})
    print("Task added successfully!")

def view_tasks():
    for i, task in enumerate(tasks, start=1):
        print(f"Task {i}: {task['task']}, Status: {task['status']}")
if not tasks:
   print("No tasks available!")
else:
    print("Tasks available:")
    view_tasks()

def complete_task():
    input_task = input("Enter the task to mark as completed: ").strip().lower()
    for task in tasks:
        if input_task == task['task'].strip().lower():
            if task['status'] == "Pending":
                task['status'] = "Completed"
                print("Task completed successfully!")
            else:
                print("Task is already completed!")
            break
    else:
        print("Task not found!")

def view_pending_tasks():
    pending_tasks = [task for task in tasks if task['status'] == "Pending"]
    if not pending_tasks:
        print("No pending tasks!")
    else:
        print("Pending tasks:")
        for i, task in enumerate(pending_tasks, start=1):
            print(f"Task {i}: {task['task']}, Status: {task['status']}")

def view_completed_tasks():
    completed_tasks = [task for task in tasks if task['status'] == "Completed"]
    if not completed_tasks:
        print("No completed tasks!")
    else:
        print("Completed tasks:")
        for i, task in enumerate(completed_tasks, start=1):
            print(f"Task {i}: {task['task']}, Status: {task['status']}")

def delete_task():
    input_task = input("Enter the task to delete: ").strip().lower()
    for task in tasks:
         if input_task == task['task'].strip().lower():
            tasks.remove(task)
            print("Task deleted successfully!")
            break
    else:
        print("Task not found!")
def dashboard():
    while True:
        print("\nDashboard:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. View Pending Tasks")
        print("5. View Completed Tasks")
        print("6. Delete Task")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            complete_task()
        elif choice == '4':
            view_pending_tasks()
        elif choice == '5':
            view_completed_tasks()
        elif choice == '6':
            delete_task()
        elif choice == '7':
            print("Exiting the planner. Have a productive day!")
            break
        else:
            print("Invalid choice! Please try again.")
dashboard()
