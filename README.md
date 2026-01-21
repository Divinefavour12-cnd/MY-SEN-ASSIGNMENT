# SEN 201 Assignment

## Task 1: Hello World
The file `hello.py` contains a simple program that displays "Hello, World".

---

## Task 2: Simple Task Manager (OO Project)

This project is a Command-Line Interface (CLI) application for managing tasks, built using Object-Oriented Programming (OOP) in Python.

### Software Development Life Cycle (SDLC)

**1. Planning**
The primary goal of this project is to create a simple tool to help users keep track of their daily tasks. The scope includes adding tasks, viewing them, marking them as completed, and deleting them.

**2. Analysis**
In this phase, user requirements were identified:
- Users need to provide a title and description for each task.
- Each task should have a unique ID and a status (Pending/Completed).
- Users should be able to see a list of all current tasks.

**3. Design**
The project follows an Object-Oriented design with two main classes:
- **Task Class**: Represents a single task entity with attributes `task_id`, `title`, `description`, and `status`.
- **TaskManager Class**: Manages a collection of `Task` objects and provides methods like `add_task()`, `view_tasks()`, `mark_completed()`, and `delete_task()`.

**4. Implementation**
The system was implemented using Python. The classes were defined in `task_manager.py`, and a `main()` loop was created to handle user input and interaction via the console.

**5. Testing**
Functionality was verified by:
- Adding multiple tasks and checking if IDs incremented correctly.
- Marking specific tasks as "Completed" and verifying the status update.
- Deleting tasks and ensuring they were removed from the list.

**6. Deployment**
The project is pushed to a GitHub repository to make it accessible for the assignment submission.

**7. Maintenance**
Future updates could include adding persistent storage (saving tasks to a file) and a Graphical User Interface (GUI).

---

## How to Run
1. Run `python hello.py` for Task 1.
2. Run `python task_manager.py` for Task 2.
