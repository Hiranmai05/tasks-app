"""
main.py
Entry point for the Tasks desktop application.
"""

import sys
from PySide6.QtWidgets import QApplication

from main_window import MainWindow
from styles import STYLESHEET


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLESHEET)
    app.setApplicationName("Tasks")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
