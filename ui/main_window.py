
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QStackedWidget,
)

from modules.calendar.page import CalendarPage
from modules.warranties.page import WarrantiesPage
from modules.future_features.page import FutureFeaturesPage
from modules.recipes.page import RecipesPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Assistente Pessoal")
        self.resize(1000, 650)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        sidebar = QWidget()
        sidebar.setFixedWidth(210)

        sidebar_layout = QVBoxLayout(sidebar)

        app_title = QLabel("Assistente")
        app_title.setStyleSheet(
            "font-size: 22px; font-weight: bold;"
        )

        sidebar_layout.addWidget(app_title)

        self.pages = QStackedWidget()

        self.home_page = self.create_home_page()
        self.calendar_page = CalendarPage()
        self.warranties_page = WarrantiesPage()
        self.recipes_page = RecipesPage()
        self.future_features_page = FutureFeaturesPage()

        self.pages.addWidget(self.home_page)
        self.pages.addWidget(self.calendar_page)
        self.pages.addWidget(self.warranties_page)
        self.pages.addWidget(self.recipes_page)
        self.pages.addWidget(self.future_features_page)

        home_button = QPushButton("Início")
        calendar_button = QPushButton("Calendário")
        warranties_button = QPushButton("Garantias")
        recipes_button = QPushButton("Receitas")
        future_features_button = QPushButton(
            "Funcionalidades futuras"
        )

        home_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(0)
        )

        calendar_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(1)
        )

        warranties_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(2)
        )

        recipes_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(3)
        )

        future_features_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(4)
        )

        sidebar_layout.addWidget(home_button)
        sidebar_layout.addWidget(calendar_button)
        sidebar_layout.addWidget(warranties_button)
        sidebar_layout.addWidget(recipes_button)
        sidebar_layout.addWidget(future_features_button)

        sidebar_layout.addStretch()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages)

    def create_home_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("Bem-vindo ao teu assistente")
        title.setStyleSheet(
            "font-size: 26px; font-weight: bold;"
        )

        description = QLabel(
            "Seleciona uma aplicação no menu lateral."
        )

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch()

        return page
