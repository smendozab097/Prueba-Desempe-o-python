from src.functionalities import *
from src.csv_functions import *


# Main app
tasks = []
file_path = "data/list_of_tasks.csv"
option = 0
while option != 8:
    menu()
    try:
        option = int(input("\nEnter the action you wish to perform (1-9): ").strip())
        if option < 1 or option > 9:
            print("Error: You should enter a number between 1 and 6.")
            option = 0
            continue
    except ValueError:
        print("Error: Invalid entry, please enter a number.")
        option = 0
        continue

    if option == 1:
        add_task(tasks)

    elif option == 2:
        show_tasks(tasks)

    elif option == 3:
        search_title = input("Enter the title of the task you wish to search for: ").strip()
        search_for_task(tasks, search_title)

    elif option == 4:

        id = int(input("Enter the task's id you want to update: "))

        new_title = validate_input("Enter the new title of the task or type '-' to keep the previous one: ", str, lambda x: not x.isdigit(), "The title can contain numbers, but it cannot be only numbers.")
        if new_title!="-":
            new_title=new_title
        else: new_title=None

        new_description = validate_input("Enter the new description or type '-' to keep the previous one: ", str, lambda x: not x.isdigit(), "The title can contain numbers, but it cannot be only numbers.") 
        if new_description!="-":
            new_description=new_description
        else: new_description=None
            
        new_priority = validate_input("Enter the new priority (1. High | 2. Medium | 3. Low) or type '-' to keep the previous one: ", str, lambda x: len(x) == 1 and x in ['-','1','2','3'],"You must choose a number from 1 to 3 or '-' to keep the previous value.") 
        if new_priority!="-":
            new_priority=new_priority
        else: new_priority=None

        new_status = validate_input("Enter the new task status ('P'/'C') or type '-' to keep the previous one: ", str, lambda x: isinstance(x, str) and len(x) == 1 and x in ['C', 'P', '-'], "Task status cannot be a number and should be 'C' or 'P' in uppercase or '-' to keep the previous value") 
        if new_status!="-":
            new_status=new_status 
        else: new_status=None
        
        new_priority=convert_input(new_priority)
        new_status=convert_input(new_status)
        
        update_task(tasks, id, new_title, new_description, new_priority, new_status)

    elif option == 5:
        title = input("Enter the task's name you want to delete: ").strip()
        delete_task(tasks, title)


    elif option == 6:
        user_path = input(f"Enter the path to save (enter para '{file_path}'): ").strip()
        save_path = user_path if user_path else file_path
        save_csv(tasks, save_path)

    elif option == 7:
        data,invalids = load_csv(file_path) 

        if data is not None:
            print(f"\nThere are {len(data)} valid task and {invalids} rows with errors")
            while True:
                decision = input("¿what do you want to do? (O)verwrite / (A)dd / (C)ancel: ").strip().upper()
                if decision == "O":
                    # Overwrite tasks
                    tasks.clear()
                    for i, p in enumerate(data, 1):
                        p['id'] = i
                        tasks.append(p)
                    print(f"tasks overwrite successfully. {len(tasks)} tasks imported.")
                    print("\n-----------------------------------\n")
                    break
                elif decision == "A":
                    # Add task without losing previous ones.
                    max_id = max([p['id'] for p in tasks], default=0)
                    for i, p in enumerate(data, max_id + 1):
                        p['id'] = i
                        tasks.append(p)
                    print(f" {len(data)} tasks added.")
                    print("\n-----------------------------------\n")
                    break
                elif decision == "C":
                    # Cancelar la carga y mantener el tasks actual
                    print("Load cancel.")
                    print("\n-----------------------------------\n")
                    break
                else:
                    print("Invalid input. Please enter'S', 'A' o 'C'.")


    elif option == 8:
        print("Leaving the program...")
    else:
        print("Invalid option, try again enter a value between 1 and 8.")
