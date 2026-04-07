def menu():
    
    print("""
          *** MENU ***
        1. Add Task
        2. Show Tasks
        3. Search for Task
        4. Update Task
        5. Delete Task
        6. Save CSV
        7. Load CSV
        8. Exit""")


def validate_input(message, type, condition=None, error_message="invalid input."):

    while True:

        value = input(message).strip()
        if not value:
            print(f"The field cannot be empty.")
            continue

        try:
            converted = type(value)
            if condition and not condition(converted):
                raise ValueError(error_message)
            return converted
        except ValueError as e:
            print(f"Error: {e}. Try again!.")


def convert_input(input):

    if input == "1":
        priority="High"
        return priority
    if input == "2":
        priority="Medium"
        return priority
    if input == "3":
        priority="Low"
        return priority
    
    if input=="C":
        status="Complete"
        return status
    if input=="P":
        status="Pending"
        return status



def add_task(tasks):

    while True:
        title = validate_input("Enter the task's title: ", str, lambda x: not x.isdigit(), "The title can contain numbers, but it cannot be only numbers.").lower()
        # Verify if a task already has that title
        if any(t['title'] == title for t in tasks):
            print(f"Error: Task '{title}' already exist. Try again with another title.")
        else:
            break 

    description = validate_input("Enter the task's description: ", str, lambda x: not x.isdigit(), "The description can contain numbers, but it cannot be only numbers.").lower()
    
    priority = validate_input("Task priority (1. High | 2. Medium | 3. Low): ", str, lambda x: len(x) == 1 and x.isdigit() and 1 <= int(x) <= 3,"You must choose a number from 1 to 3.")

    status = validate_input("Enter task status - Pending (P) / Complete (C)): ", str, lambda x: isinstance(x, str) and len(x) == 1 and x in ['C', 'P'], "Task status cannot be a number and should be 'C' or 'P' in uppercase")

    priority=convert_input(priority)
    status=convert_input(status)

    id = len(tasks) + 1
    task = {
                "id": id, 
                "title": title, 
                "description": description, 
                "priority": priority,
                "status": status}
    
    tasks.append(task)
    print("-----------------------------------\n")
    print(f"Task [{id}] added - Title: {title} | Description: {description} | Priority: {priority} | Status: {status}")
    print("\n-----------------------------------\n")


def show_tasks(tasks):

    if not tasks:
        print("\n-----------------------------------\n")
        print("Tasks is empty.")
        print("\n-----------------------------------\n")
        return
    print("\n-----------------------------------")
    print("""
    Tasks:
          """)
    for task in tasks:
        print(f"[{task['id']}] - {task['title']} | Description: {task['description']} | Priority: {task['priority']} | Status: {task['status']}")
    print("\n-----------------------------------\n")



def search_for_task(tasks, id):

    print("\n-----------------------------------\n")
    for t in tasks:
        if t['id'] == id:
            print(t)
            return
    print("Task not found.")



def update_task(tasks, id,new_title=None, new_description=None, new_priority=None, new_status=None):

    for t in tasks:
        if t['id'] == id:
            if new_title is not None:
                t['description'] = new_title
            if new_description is not None:
                t['description'] = new_description
            if new_priority is not None:
                t['priority'] = new_priority
            if new_status is not None:
                t['status'] = new_status
            print("\n-----------------------------------\n")
            print(f"Task '{id}' updated.")
            print(f"""
    New title: {t['title'] if new_title else 'No changes'}
    New description: {t['description'] if new_description else 'No changes'} 
    New Priority: {t['priority'] if new_priority else 'No changes'} 
    New Status: {t['status'] if new_status else 'No changes'}.""")
            print("\n-----------------------------------\n")
            return
    print("Task not found.")

def delete_task(tasks, title):

    tasks[:] = [t for t in tasks if t['title'] != title]
    print(f"Task '{title}' has been deleted.")
    print("\n-----------------------------------\n")

