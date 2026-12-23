# Study Planner

A clean, beginner-friendly desktop study planner built with **Python** and **Tkinter**. Organize your study tasks, set due dates, choose priorities, and track your progress from one simple dashboard.

## Features

- Add tasks with a title, subject, due date, and priority.
- Mark tasks as completed or pending.
- Delete tasks you no longer need.
- Filter the task list: All, Pending, or Completed.
- View total, pending, and completed task counts.
- Automatically save tasks locally in a JSON file.
- Highlight overdue tasks.
- Uses Python's standard library—no external packages required.

## Preview

The app opens as a desktop dashboard with a purple header, progress summary cards, a task entry form, and a task table.

## Requirements

- Python 3.10 or newer recommended.
- Tkinter (included with most standard Python installations).

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/study-planner.git
cd study-planner
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Run the application

```bash
python app.py
```

On some systems, use:

```bash
python3 app.py
```

The application creates `data/tasks.json` automatically when you add your first task.

## How to use

1. Enter a task name, such as **Revise Chapter 2**.
2. Enter the subject, such as **Biology**.
3. Set a due date using `YYYY-MM-DD` format.
4. Select Low, Medium, or High priority.
5. Click **Add task**.
6. Select a task in the table and use **Mark complete / pending** to update it.
7. Use the filter to view all, pending, or completed tasks.

## Project structure

```text
study-planner/
├── app.py              # Main Tkinter application
├── README.md           # Project documentation
├── .gitignore          # Files Git should ignore
└── data/
    └── .gitkeep        # Keeps the data folder in Git
```

> Your personal task data is stored in `data/tasks.json`. This file is intentionally ignored by Git so your private study tasks are not uploaded to the repository.

## Concepts demonstrated

This project is useful for practicing beginner Python concepts:

- Variables and data types
- Lists and dictionaries
- Functions and classes
- File handling with JSON
- Exception handling and input validation
- Sorting and filtering data
- Building a graphical user interface with Tkinter

## Future improvements

Ideas for extending the project:

- Add a search bar.
- Add study session timers.
- Add task editing.
- Add weekly progress charts.
- Add reminders and notifications.
- Export tasks to CSV.

## Contributing

Contributions and suggestions are welcome. You can fork this repository, create a feature branch, and open a pull request.

## License

This project is open source and available under the [MIT License](LICENSE).

---

**Built with Python 🐍**
