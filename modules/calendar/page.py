from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
)


class CalendarPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("Calendário")
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        description = QLabel(
            "Aqui poderás gerir os teus eventos "
            "e lembretes."
        )

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch()