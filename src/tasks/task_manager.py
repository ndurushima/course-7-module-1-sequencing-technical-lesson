tasks = ["Buy groceries", "Finish project", "Call mom", "Send email", "Clean room"]

def display_tasks(task_list):
    print("\nCurrent To-Do List:")
    for index, task in enumerate(task_list, start=1):
        print(f"{index}. {task}")

display_tasks(tasks)

def filter_tasks(task_list, keyword):
    filtered = [task for task in task_list if keyword.lower() in task.lower()]
    print(f"\nTasks matching '{keyword}':")
    display_tasks(filtered)

filter_tasks(tasks, "project")

def task_generator(task_list, keyword):
    return (task for task in task_list if keyword.lower() in task.lower())

# Creating a generator for "project" tasks
project_tasks = task_generator(tasks, "project")

# Retrieving tasks lazily
print(next(project_tasks))  # Output: 'Finish project'

filtered_tasks = [task for task in tasks if "project" in task.lower()]
print("\nUpdated To-Do List:", filtered_tasks)
