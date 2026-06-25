# Tasks

A clean, minimal desktop task and notes manager built with Python and PySide6 (Qt6).

![Tasks app screenshot](docs/screenshot.png)

## Features

- Create, edit, and delete tasks
- Organize tasks into custom categories
- Attach notes to any task
- Set due dates, with automatic overdue highlighting
- Mark tasks complete (with strike-through styling)
- Live search across titles and notes
- Local persistence via SQLite — no account, no cloud, no setup
- Clean dark UI

## Tech stack

- **Python 3.10+**
- **PySide6** (Qt6 bindings) for the GUI
- **SQLite** (via the standard library `sqlite3` module) for storage

## Getting started

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/tasks-app.git
   cd tasks-app
   ```

2. (Recommended) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   python src/main.py
   ```

Your tasks are stored locally in `~/.taskmanager/tasks.db`, created automatically on first run.

## Project structure

```
tasks-app/
├── src/
│   ├── main.py          # Application entry point
│   ├── main_window.py   # Main window: sidebar, search bar, task list
│   ├── task_widget.py    # Individual task row widget
│   ├── task_dialog.py    # Add/edit task dialog
│   ├── database.py      # SQLite persistence layer
│   └── styles.py         # Centralized QSS stylesheet
├── requirements.txt
└── README.md
```

## Why this project

This was built as a portfolio piece to demonstrate:
- Structuring a desktop GUI app cleanly (separating UI, data, and styling layers)
- Working with Qt/PySide6 widgets, layouts, and signals
- Using SQLite as a lightweight embedded database
- Applying a deliberate, custom visual design rather than default widget styling

## License

MIT — see [LICENSE](LICENSE).
