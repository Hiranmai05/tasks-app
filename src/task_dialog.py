"""
task_dialog.py
Dialog window for creating or editing a task.
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, QTextEdit,
    QComboBox, QDateEdit, QPushButton, QLabel, QCheckBox
)
from PySide6.QtCore import QDate


class TaskDialog(QDialog):
    """Modal dialog for creating or editing a task."""

    def __init__(self, parent=None, categories=None, task=None):
        super().__init__(parent)
        self.categories = categories or []
        self.task = task  # sqlite3.Row if editing, None if creating
        self.setWindowTitle("Edit Task" if task else "New Task")
        self.setMinimumWidth(420)
        self._build_ui()
        if task:
            self._populate_from_task(task)

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        layout.addWidget(QLabel("Title"))
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("What needs to be done?")
        layout.addWidget(self.title_input)

        layout.addWidget(QLabel("Category"))
        self.category_combo = QComboBox()
        for cat in self.categories:
            self.category_combo.addItem(cat["name"], cat["id"])
        layout.addWidget(self.category_combo)

        date_row = QHBoxLayout()
        self.has_due_date = QCheckBox("Set due date")
        self.has_due_date.toggled.connect(self._toggle_date)
        date_row.addWidget(self.has_due_date)
        self.due_date_input = QDateEdit()
        self.due_date_input.setCalendarPopup(True)
        self.due_date_input.setDate(QDate.currentDate())
        self.due_date_input.setEnabled(False)
        date_row.addWidget(self.due_date_input)
        layout.addLayout(date_row)

        layout.addWidget(QLabel("Notes"))
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("Add any extra details...")
        self.notes_input.setMinimumHeight(120)
        layout.addWidget(self.notes_input)

        btn_row = QHBoxLayout()
        btn_row.addStretch()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        save_btn = QPushButton("Save")
        save_btn.setObjectName("primaryButton")
        save_btn.setDefault(True)
        save_btn.clicked.connect(self._on_save)
        btn_row.addWidget(cancel_btn)
        btn_row.addWidget(save_btn)
        layout.addLayout(btn_row)

    def _toggle_date(self, checked: bool):
        self.due_date_input.setEnabled(checked)

    def _populate_from_task(self, task):
        self.title_input.setText(task["title"])
        self.notes_input.setPlainText(task["notes"] or "")
        if task["category_id"] is not None:
            idx = self.category_combo.findData(task["category_id"])
            if idx >= 0:
                self.category_combo.setCurrentIndex(idx)
        if task["due_date"]:
            self.has_due_date.setChecked(True)
            qdate = QDate.fromString(task["due_date"], "yyyy-MM-dd")
            if qdate.isValid():
                self.due_date_input.setDate(qdate)

    def _on_save(self):
        if not self.title_input.text().strip():
            self.title_input.setFocus()
            return
        self.accept()

    def get_data(self) -> dict:
        return {
            "title": self.title_input.text().strip(),
            "notes": self.notes_input.toPlainText().strip(),
            "category_id": self.category_combo.currentData(),
            "due_date": self.due_date_input.date().toString("yyyy-MM-dd")
                        if self.has_due_date.isChecked() else None,
        }
