"""
styles.py
Centralized QSS stylesheet for the app. Kept separate so the visual
identity can be tweaked without touching layout/logic code.
"""

STYLESHEET = """
QWidget {
    background-color: #1c1d22;
    color: #e8e6e1;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 13px;
}

QMainWindow {
    background-color: #1c1d22;
}

#sidebar {
    background-color: #15161a;
    border-right: 1px solid #2a2b31;
}

#appTitle {
    font-family: "Georgia", "Times New Roman", serif;
    font-size: 22px;
    font-weight: bold;
    color: #f4a259;
    padding: 18px 16px 4px 16px;
}

#appSubtitle {
    color: #7d7f8a;
    font-size: 11px;
    padding: 0px 16px 16px 16px;
}

#categoryList {
    background-color: transparent;
    border: none;
    outline: none;
}

#categoryList::item {
    padding: 9px 14px;
    border-radius: 6px;
    margin: 2px 8px;
}

#categoryList::item:selected {
    background-color: #2a2b3a;
    color: #f4a259;
}

#categoryList::item:hover:!selected {
    background-color: #21222a;
}

#topBar {
    background-color: #1c1d22;
    border-bottom: 1px solid #2a2b31;
}

QLineEdit, QTextEdit, QDateEdit, QComboBox {
    background-color: #25262e;
    border: 1px solid #34353e;
    border-radius: 6px;
    padding: 7px 10px;
    color: #e8e6e1;
    selection-background-color: #f4a259;
    selection-color: #1c1d22;
}

QLineEdit:focus, QTextEdit:focus, QDateEdit:focus, QComboBox:focus {
    border: 1px solid #f4a259;
}

QComboBox::drop-down {
    border: none;
}

QPushButton {
    background-color: #2a2b35;
    border: 1px solid #383942;
    border-radius: 6px;
    padding: 8px 16px;
    color: #e8e6e1;
}

QPushButton:hover {
    background-color: #34353e;
}

QPushButton:pressed {
    background-color: #1f2026;
}

#primaryButton {
    background-color: #f4a259;
    border: none;
    color: #1c1d22;
    font-weight: 600;
}

#primaryButton:hover {
    background-color: #f7b677;
}

#primaryButton:pressed {
    background-color: #e08f43;
}

#ghostButton, #dangerGhostButton {
    background-color: transparent;
    border: none;
    color: #8a8d99;
    padding: 4px 10px;
    font-size: 12px;
}

#ghostButton:hover {
    color: #f4a259;
    background-color: transparent;
}

#dangerGhostButton:hover {
    color: #e06464;
    background-color: transparent;
}

#addTaskButton {
    background-color: #f4a259;
    color: #1c1d22;
    border: none;
    border-radius: 6px;
    padding: 9px 18px;
    font-weight: 600;
}

#addTaskButton:hover {
    background-color: #f7b677;
}

#taskCard {
    background-color: #23242c;
    border: 1px solid #2e2f38;
    border-radius: 8px;
}

#taskCard:hover {
    border: 1px solid #3c3d48;
}

#taskTitle {
    font-size: 14px;
    color: #e8e6e1;
}

#taskTitleDone {
    font-size: 14px;
    color: #6b6d77;
    text-decoration: line-through;
}

#taskMeta {
    font-size: 11px;
    color: #8a8d99;
}

#taskMetaOverdue {
    font-size: 11px;
    color: #e06464;
    font-weight: 600;
}

#emptyState {
    color: #6b6d77;
    font-size: 14px;
    padding: 60px;
    qproperty-alignment: AlignCenter;
}

QScrollArea {
    border: none;
    background-color: transparent;
}

QScrollBar:vertical {
    background: transparent;
    width: 10px;
}

QScrollBar::handle:vertical {
    background: #34353e;
    border-radius: 5px;
    min-height: 24px;
}

QScrollBar::handle:vertical:hover {
    background: #41424d;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 2px solid #4a4c57;
    background-color: #1c1d22;
}

QCheckBox::indicator:checked {
    background-color: #f4a259;
    border: 2px solid #f4a259;
}

QCalendarWidget {
    background-color: #25262e;
}
"""
