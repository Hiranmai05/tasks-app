"""
task_widget.py
A single task row widget shown in the task list.
"""

from datetime import datetime
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QCheckBox, QPushButton
)
from PySide6.QtCore import Signal, Qt


class TaskWidget(QWidget):
    """Renders a single task as a row with checkbox, title, meta info, and actions."""

    toggled = Signal(int, bool)
    edit_requested = Signal(int)
    delete_requested = Signal(int)

    def __init__(self, task_row, parent=None):
        super().__init__(parent)
        self.task_id = task_row["id"]
        self.task_row = task_row
        self._build_ui(task_row)

    def _build_ui(self, task):
        self.setObjectName("taskCard")
        outer = QHBoxLayout(self)
        outer.setContentsMargins(12, 10, 12, 10)
        outer.setSpacing(10)

        self.checkbox = QCheckBox()
        self.checkbox.setChecked(bool(task["completed"]))
        self.checkbox.toggled.connect(lambda checked: self.toggled.emit(self.task_id, checked))
        outer.addWidget(self.checkbox)

        text_col = QVBoxLayout()
        text_col.setSpacing(2)

        title_label = QLabel(task["title"])
        title_label.setObjectName("taskTitle")
        if task["completed"]:
            title_label.setObjectName("taskTitleDone")
        text_col.addWidget(title_label)

        meta_parts = []
        if task["category_name"]:
            meta_parts.append(task["category_name"])
        if task["due_date"]:
            meta_parts.append(self._format_due(task["due_date"]))
        if meta_parts:
            meta_label = QLabel("  •  ".join(meta_parts))
            meta_label.setObjectName("taskMeta")
            if task["due_date"] and self._is_overdue(task["due_date"]) and not task["completed"]:
                meta_label.setObjectName("taskMetaOverdue")
            text_col.addWidget(meta_label)

        outer.addLayout(text_col, stretch=1)

        edit_btn = QPushButton("Edit")
        edit_btn.setObjectName("ghostButton")
        edit_btn.clicked.connect(lambda: self.edit_requested.emit(self.task_id))
        outer.addWidget(edit_btn)

        delete_btn = QPushButton("Delete")
        delete_btn.setObjectName("dangerGhostButton")
        delete_btn.clicked.connect(lambda: self.delete_requested.emit(self.task_id))
        outer.addWidget(delete_btn)

    @staticmethod
    def _is_overdue(due_date_str: str) -> bool:
        try:
            due = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            return due < datetime.now().date()
        except ValueError:
            return False

    @staticmethod
    def _format_due(due_date_str: str) -> str:
        try:
            due = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            today = datetime.now().date()
            delta = (due - today).days
            if delta == 0:
                return "Due today"
            elif delta == 1:
                return "Due tomorrow"
            elif delta < 0:
                return f"Overdue by {abs(delta)}d"
            else:
                return f"Due {due.strftime('%b %d')}"
        except ValueError:
            return due_date_str
