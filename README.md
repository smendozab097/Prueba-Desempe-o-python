# Prueba-Desempeno-python

This is a console-based application designed for task management. The system allows for complete CRUD (Create, Read, Update, Delete) operations, ensuring that task data is handled through structured memory using lists and dictionaries. 

**Features The system includes the following core functionalities:**

*Add Task:* Add new tasks with a unique ID, title, description, priority and status.

*Show Tasks:* Display a complete list of all registered tasks.

*Search for task:* Locate a specific task using its title.

*Update Task:* Modify existing data for a specific task.

*Delete Task:* Remove a task record from the system.


*Modular Design:* Every feature is encapsulated within specific functions with parameters and return values.

*Data Structures:* Utilizes a list of dictionaries to store tasks records dynamically.

*Data Persistence:* Capability to save and load data using .csv files to maintain information between sessions.

*Error Handling:* Basic exception handling to prevent the program from crashing during invalid inputs using try except for this.

    
**How to Run**

* Ensure you have Python 3.x installed on your system.
* Clone or download the project files.
* Open your terminal or command prompt.
* Navigate to the project directory.
* Run the application using the following command: python app.py

# Usage Example Upon execution, you will see an interactive menu:

    Select Option 1 to register a task.
    Enter the required details (title, description, etc.).
    Select Option 2 to verify the task appears in the general list.
    Use the Search or Update functions to manage the specific record.
    Choose the Exit option (6) to close the program safely.

Author: Sebastian Mendoza Brieva | cc 1143461186 | clan 10