"""
main_window.py
The main application window: sidebar with categories, top bar with
search/add, and a scrollable list of task cards.
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QLineEdit, QPushButton, QScrollArea, QFrame,
    QMessageBox, QInputDialog
)
from PySide6.QtCore import Qt

from database import Database
from task_widget import TaskWidget
from task_dialog import TaskDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.current_category_id = None  # None = "All"
        self.setWindowTitle("Tasks")
        self.resize(900, 620)
        self._build_ui()
        self._load_categories()
        self._refresh_tasks()

    # ---------------- UI construction ----------------

    def _build_ui(self):
        central = QWidget()
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self._build_sidebar())
        root.addWidget(self._build_main_panel(), stretch=1)

        self.setCentralWidget(central)

    def _build_sidebar(self) -> QWidget:
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        title = QLabel("Tasks")
        title.setObjectName("appTitle")
        layout.addWidget(title)

        subtitle = QLabel("Stay on top of things")
        subtitle.setObjectName("appSubtitle")
        layout.addWidget(subtitle)

        self.category_list = QListWidget()
        self.category_list.setObjectName("categoryList")
        self.category_list.itemClicked.connect(self._on_category_selected)
        layout.addWidget(self.category_list, stretch=1)

        add_cat_btn = QPushButton("+ Add category")
        add_cat_btn.setObjectName("ghostButton")
        add_cat_btn.clicked.connect(self._on_add_category)
        layout.addWidget(add_cat_btn)
        layout.addSpacing(12)

        return sidebar

    def _build_main_panel(self) -> QWidget:
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self._build_top_bar())

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setContentsMargins(24, 16, 24, 24)
        self.scroll_layout.setSpacing(10)
        self.scroll_layout.addStretch()
        self.scroll_area.setWidget(self.scroll_content)
        layout.addWidget(self.scroll_area, stretch=1)

        return panel

    def _build_top_bar(self) -> QWidget:
        bar = QFrame()
        bar.setObjectName("topBar")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(24, 16, 24, 16)
        layout.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search tasks...")
        self.search_input.textChanged.connect(self._refresh_tasks)
        layout.addWidget(self.search_input, stretch=1)

        add_btn = QPushButton("+ New task")
        add_btn.setObjectName("addTaskButton")
        add_btn.clicked.connect(self._on_add_task)
        layout.addWidget(add_btn)

        return bar

    # ---------------- Data loading ----------------

    def _load_categories(self):
        self.category_list.clear()
        all_item = QListWidgetItem("All tasks")
        all_item.setData(Qt.UserRole, None)
        self.category_list.addItem(all_item)
        self.category_list.setCurrentItem(all_item)

        for cat in self.db.get_categories():
            item = QListWidgetItem(cat["name"])
            item.setData(Qt.UserRole, cat["id"])
            self.category_list.addItem(item)

    def _on_category_selected(self, item: QListWidgetItem):
        self.current_category_id = item.data(Qt.UserRole)
        self._refresh_tasks()

    def _refresh_tasks(self):
        # Remove every item from the layout (including the trailing stretch),
        # immediately reparenting any widgets so stale rows can't briefly
        # coexist with new ones. The stretch is re-added at the end.
        while self.scroll_layout.count() > 0:
            item = self.scroll_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        search_text = self.search_input.text().strip() or None
        tasks = self.db.get_tasks(
            category_id=self.current_category_id,
            search=search_text,
        )

        if not tasks:
            empty = QLabel("No tasks here yet. Add one to get started.")
            empty.setObjectName("emptyState")
            self.scroll_layout.addWidget(empty)
            self.scroll_layout.addStretch()
            return

        for task in tasks:
            widget = TaskWidget(task)
            widget.toggled.connect(self._on_task_toggled)
            widget.edit_requested.connect(self._on_edit_task)
            widget.delete_requested.connect(self._on_delete_task)
            self.scroll_layout.addWidget(widget)
        self.scroll_layout.addStretch()

    # ---------------- Actions ----------------

    def _on_add_category(self):
        name, ok = QInputDialog.getText(self, "New category", "Category name:")
        if ok and name.strip():
            try:
                self.db.add_category(name.strip())
                self._load_categories()
            except Exception:
                QMessageBox.warning(self, "Couldn't add category",
                                     "A category with that name may already exist.")

    def _on_add_task(self):
        categories = self.db.get_categories()
        dialog = TaskDialog(self, categories=categories)
        if dialog.exec():
            data = dialog.get_data()
            self.db.add_task(**data)
            self._refresh_tasks()

    def _on_edit_task(self, task_id: int):
        categories = self.db.get_categories()
        task_row = next((t for t in self.db.get_tasks() if t["id"] == task_id), None)
        if not task_row:
            return
        dialog = TaskDialog(self, categories=categories, task=task_row)
        if dialog.exec():
            data = dialog.get_data()
            self.db.update_task(task_id, **data)
            self._refresh_tasks()

    def _on_delete_task(self, task_id: int):
        reply = QMessageBox.question(
            self, "Delete task",
            "Are you sure you want to delete this task?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.db.delete_task(task_id)
            self._refresh_tasks()

    def _on_task_toggled(self, task_id: int, checked: bool):
        self.db.update_task(task_id, completed=1 if checked else 0)
        self._refresh_tasks()

    def closeEvent(self, event):
        self.db.close()
        event.accept()
