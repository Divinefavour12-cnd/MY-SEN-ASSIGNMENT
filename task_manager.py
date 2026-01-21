class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = "Pending"

    def __str__(self):
        return f"[{self.task_id}] {self.title} - {self.status}\n    {self.description}"

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description):
        new_task = Task(self.next_id, title, description)
        self.tasks.append(new_task)
        self.next_id += 1
        print(f"Task '{title}' added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        for task in self.tasks:
            print(task)

    def mark_completed(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                task.status = "Completed"
                print(f"Task {task_id} marked as completed.")
                return
        print(f"Task {task_id} not found.")

    def delete_task(self, task_id):
        for i, task in enumerate(self.tasks):
            if task.task_id == task_id:
                del self.tasks[i]
                print(f"Task {task_id} deleted successfully.")
                return
        print(f"Task {task_id} not found.")

def main():
    manager = TaskManager()
    
    while True:
        print("\n--- Task Manager Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            title = input("Enter title: ")
            description = input("Enter description: ")
            manager.add_task(title, description)
        elif choice == '2':
            manager.view_tasks()
        elif choice == '3':
            try:
                tid = int(input("Enter task ID: "))
                manager.mark_completed(tid)
            except ValueError:
                print("Invalid ID.")
        elif choice == '4':
            try:
                tid = int(input("Enter task ID: "))
                manager.delete_task(tid)
            except ValueError:
                print("Invalid ID.")
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
