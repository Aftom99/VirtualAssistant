import sys

from PySide6.QtWidgets import QApplication
from app.database import initialize_database
from ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)

    initialize_database()

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()