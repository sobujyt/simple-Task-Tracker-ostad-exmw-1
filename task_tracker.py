class TaskManager:
    def __init__(self):
        # Requirement 4
        self.tasks = []

    def add_task(self):
        # Requirement 2 and 6
        title = input("Enter Title: ")
        description = input("Enter Description: ")
        
        # Requirement 3
        new_task = {
            "title": title,
            "description": description
        }
        self.tasks.append(new_task)
        print("Task added successfully!")

    def view_tasks(self):
        # Requirement 2
        if not self.tasks:
            print("\nNo tasks found.")
        else:
            print("\n--- Your Tasks ---")
            for index, task in enumerate(self.tasks, start=1):
                print(f"{index}. Title: {task['title']}")
                print(f"   Description: {task['description']}")

    def delete_task(self):
        # Requirement 2
        if not self.tasks:
            print("\nNothing to delete.")
            return
            
        self.view_tasks()
        try:
            task_num = int(input("\nEnter the task number to delete: "))
            if 1 <= task_num <= len(self.tasks):
                removed = self.tasks.pop(task_num - 1)
                print(f"Task '{removed['title']}' deleted successfully!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    manager = TaskManager()
    
    # Requirement 5 and 7
    while True:
        print("\n===== Task Tracker =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            manager.add_task()
        elif choice == '2':
            manager.view_tasks()
        elif choice == '3':
            manager.delete_task()
        elif choice == '4':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
