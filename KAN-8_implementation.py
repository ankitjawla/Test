Sure! Since your user story is simply *"create my simple app"*, I’ll give you a basic Python example of a simple app.  
Let’s make a **command-line To-Do List application** as a starting point. It will allow you to add, view, and remove tasks.

Here’s the sample Python code:

```python
# simple_app.py
# A simple command-line To-Do List application

def show_menu():
    print("\n--- My Simple App: To-Do List ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet!")
    else:
        print("\nYour tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task}")

def add_task(tasks):
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        print(f"Task '{task}' added!")
    else:
        print("Task cannot be empty.")

def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to remove: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Task '{removed}' removed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
```

### How to run:
1. Save the code to a file named `simple_app.py`.
2. Open your terminal or command prompt.
3. Run:
   ```bash
   python simple_app.py
   ```
4. Follow the menu prompts to interact with your simple app.

---

If you want, I can also make this **simple app** as a **web app** using Flask so it runs in a browser.  
Do you want me to upgrade it to a web version?