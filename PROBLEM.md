# PROBLEM.md  
## CLI Todo Application

### Duration
60 minutes

---

# Overview

Build a **command-line Todo application** in Python.

The goal is to evaluate:

- Core Python fluency
- Data modeling
- Control flow
- Input validation
- Code organization
- Clean design decisions

The application will run in the terminal and maintain tasks **in memory** (no database required).

---

# Functional Requirements

## 1. Display Menu

When the program starts, display a menu:

```
==== TODO APP ====

1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Exit

Select an option (1-5):
```

The menu should be shown repeatedly until the user exits.

---

## 2. Add Task

When the user selects **Add Task**:

- Prompt for a task description
- Add the task to an in-memory collection
- Each task must have:
  - A unique numeric ID
  - A description
  - A completion status (initially incomplete)

Example:

```
Add task: Buy milk
Task added.
```

---

## 3. View Tasks

When the user selects **View Tasks**:

- Display all tasks in a formatted list

Example:

```
[ ] Task 1: Buy milk
[X] Task 2: Finish homework
[ ] Task 3: Call John
```

Where:
- `[ ]` = incomplete
- `[X]` = completed

If no tasks exist:

```
Task list is empty.
```

---

## 4. Complete Task

When the user selects **Complete Task**:

- Ask for task ID
- Mark the corresponding task as completed

If task ID is invalid:

```
Invalid task id.
```

---

## 5. Delete Task

When the user selects **Delete Task**:

- Ask for task ID
- Remove the task from the collection

If task ID is invalid:

```
Invalid task id.
```

---

## 6. Exit

When the user selects **Exit**, terminate the program cleanly.

---

# Technical Constraints

- Use Python 3.10+
- Store tasks in memory (list or appropriate structure)
- No external libraries
- No persistence required
- No GUI

---

# Input Validation Requirements

The program must handle:

- Non-integer menu input
- Invalid menu selections
- Non-integer task ID input
- Non-existent task IDs
- Empty task list edge cases

The program must **not crash** due to user input.

---

# Expected Design Quality

We expect:

- Clear separation of concerns
- Small, focused functions
- Avoid unnecessary global state
- Meaningful variable names
- Clean control flow

---

# Suggested Structure (Not Mandatory)

You may consider:

- A `Task` model (class or dataclass)
- Functions for each command
- A dispatch mechanism instead of long if/elif chains
- A `main()` entry point

---

# Stretch Goals (If Time Permits)

- Refactor to eliminate branching hierarchy
- Add JSON persistence
- Add task timestamps
- Sort tasks
- Add command aliases

---

# Evaluation Criteria

| Area | What We Look For |
|------|------------------|
| Correctness | All required features work |
| Robustness | Handles invalid input safely |
| Code Structure | Logical decomposition |
| Python Fluency | Idiomatic usage |
| Design Thinking | Clean architecture choices |
| Communication | Explains decisions clearly |

---

# Discussion Portion (Last 10–15 Minutes)

Be prepared to discuss:

- How you would persist tasks to disk
- How you would expose this as a REST API
- How you would test this
- How you would scale this design

---

# Deliverable

A single runnable Python script:

```
python todo.py
```

The program should execute interactively in the terminal.
