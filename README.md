
# StudyMate – Student Task Manager

#### Video Demo: 

#### Description:

StudyMate is a simple command-line application built using Python. It helps students organize their academic tasks and keep track of their study responsibilities.

Students often have assignments, exercises, exams, and other deadlines from different subjects. Managing all these tasks can become difficult. StudyMate provides a simple solution by allowing users to add, view, complete, and delete tasks.

The application displays a menu that allows the user to choose between six options:

1. Add a new task.
2. View all tasks.
3. Mark a task as completed.
4. Delete a task.
5. Show task statistics.
6. Exit the application.

When adding a task, the user enters the subject name, task title, and due date. The date must follow the YYYY-MM-DD format. The application validates the information before saving the task.

StudyMate uses a JSON file to store tasks. This means that tasks remain saved even after the program is closed. When the application starts again, it loads the previously saved tasks.

The project contains several functions. The `load_tasks` function reads saved tasks from the JSON file. The `save_tasks` function stores the current tasks. The `add_task` function creates a new task and validates its information. The `complete_task` function changes a task's status to completed. The `delete_task` function removes a selected task. The `show_statistics` function calculates the total number of tasks, completed tasks, and pending tasks.

The `main` function controls the application and displays the menu. It receives the user's choice and calls the appropriate function.

I also created a separate test file called `test_project.py`. It uses pytest to test the main functions and check that invalid inputs are handled correctly.

The project uses Python's built-in libraries, including json, datetime, and pathlib. Pytest is used for testing.

I chose this project because it solves a problem that many students face. It also gave me an opportunity to practice Python functions, loops, conditions, exceptions, file handling, JSON data, and automated testing.

#### Files:

- `project.py`: Main application.
- `test_project.py`: Automated tests.
- `requirements.txt`: Required testing library.
- `README.md`: Project documentation.
