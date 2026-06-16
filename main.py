from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks


def prompt_task_details():
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()
    return title, description, due_date


def display_tasks(task_list):
    if not task_list:
        print("No tasks to display.")
        return

    for index, task in enumerate(task_list):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index + 1}. {task['title']} ({status})")
        print(f"   Description: {task['description']}")
        print(f"   Due Date: {task['due_date']}")
        print(f"   Created At: {task['created_at']}")
        print()


def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        try:
            choice = input("Enter your choice (1-5): ").strip()
        except EOFError:
            print("Exiting the program...")
            break

        if choice == "1":
            try:
                title, description, due_date = prompt_task_details()
                add_task(title, description, due_date)
                print("Task added successfully!")
            except EOFError:
                print("Exiting the program...")
                break
            except Exception as error:
                print(f"Error adding task: {error}")

        elif choice == "2":
            if not tasks:
                print("No tasks available to mark as complete.")
                continue

            display_tasks(tasks)
            try:
                index_input = input("Enter the number of the task to mark as complete: ").strip()
            except EOFError:
                print("Exiting the program...")
                break
            try:
                index = int(index_input) - 1
                mark_task_as_complete(index)
                print("Task marked as complete!")
            except Exception as error:
                print(f"Error marking task as complete: {error}")

        elif choice == "3":
            pending = view_pending_tasks()
            print("Pending Tasks:")
            display_tasks(pending)

        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress}% of tasks completed.")

        elif choice == "5":
            print("Exiting the program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
