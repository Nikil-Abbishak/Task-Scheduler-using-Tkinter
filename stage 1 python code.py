import os

# List to store tasks
tasks = []

# Function to add a task to the list
def add_task():
    while True:
        # Prompting user for task details with input validation
        task_name = input("Enter task name: ")
        if not task_name.strip():
            print("Task name cannot be empty. Please try again.")
            continue

        task_description = input("Enter task description: ")
        if not task_description.strip():
            print("Task description cannot be empty. Please try again.")
            continue

        task_priority = input("Enter task priority (e.g., High, Medium, Low): ").lower()
        if task_priority not in ["high", "medium", "low"]:
            print("Invalid priority. Please enter 'High', 'Medium', or 'Low'.")
            continue

        task_due_date = input("Enter task due date (e.g., YYYY-MM-DD): ")
        if len(task_due_date) != 10 or not task_due_date[4] == '-' or not task_due_date[7] == '-':
            print("Invalid date format. Please enter the date in the format YYYY-MM-DD.")
            continue

        # Creating a task as a list of details and appending it to tasks
        task = [task_name, task_description, task_priority.capitalize(), task_due_date]
        tasks.append(task)
        print(f"Task '{task_name}' added successfully.\n")
        break

# Function to view all tasks
def view_tasks():
    if not tasks:
        print("No tasks available.\n")
        return

    print("Current tasks:")
    count = 1
    for task in tasks:
        print(f"{count}. Name: {task[0]}\n+ Description: {task[1]}\n+ Priority: {task[2]}\n+ Due Date: {task[3]}\n")
        count += 1
    print()

# Function to update an existing task
def update_task():
    if not tasks:
        print("No tasks to update.\n")
        return
    
    # Displaying all tasks
    view_tasks()
    
    while True:
        # Prompting the user to select a task to update
        try:
            task_number = int(input("Enter the task number to update: "))
            if task_number < 1 or task_number > len(tasks):
                raise ValueError
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
            continue
        break
    
    # Updating the task details
    task = tasks[task_number - 1]
    print(f"Updating task: {task[0]}")
    
    task[0] = input("Enter new task name (or press Enter to keep current): ") or task[0]
    task[1] = input("Enter new task description (or press Enter to keep current): ") or task[1]
    
    while True:
        task[2] = input("Enter new task priority (e.g., High, Medium, Low, or press Enter to keep current): ").lower()
        if task[2] in ["high", "medium", "low"]:
            task[2] = task[2].capitalize()
            break
        elif not task[2]:
            task[2] = task[2] or task[2]
            break
        else:
            print("Invalid priority. Please enter 'High', 'Medium', or 'Low'.")
    
    while True:
        task[3] = input("Enter new task due date (e.g., YYYY-MM-DD, or press Enter to keep current): ") or task[3]
        if len(task[3]) == 10 and task[3][4] == '-' and task[3][7] == '-':
            break
        elif task[3]:
            print("Invalid date format. Please enter the date in the format YYYY-MM-DD.")
        else:
            break
    
    print("Task updated successfully.\n")

# Function to delete a task
def delete_task():
    if not tasks:
        print("No tasks to delete.\n")
        return

    # Displaying all tasks
    view_tasks()
    
    while True:
        # Prompting the user to select a task to delete
        try:
            task_number = int(input("Enter task number to delete: "))
            if task_number < 1 or task_number > len(tasks):
                raise IndexError  # Raise IndexError if the task number is out of range
        except ValueError:
            print("Invalid task number. Please enter an integer!")
        except IndexError:
            print("Invalid task number. Please enter a valid task number!")
        else:
            #To remove the task from the list
            removed_task = tasks[task_number - 1]
            del tasks[task_number - 1]
            print(f"Task '{removed_task.strip()}' deleted successfully.")

# Main function to run the task manager system
def main():
    while True:
        # Displaying the menu options
        print("Personal Task Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        
        # Taking user input for selecting an option
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

# Calling the main function to run the program
if __name__ == "__main__":
    main()
