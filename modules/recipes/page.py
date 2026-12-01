
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
    QDialog,
    QDialogButtonBox,
    QComboBox,
    QTextEdit,
    QSpinBox,
)

from app import database


RECIPE_CATEGORIES = [
    "Pequeno-almoço",
    "Almoço/Jantar",
    "Entrada",
    "Sobremesa",
    "Snack",
    "Bebidas",
    "Outros",
]


class RecipeDialog(QDialog):
    def __init__(self, parent=None, recipe=None):
        super().__init__(parent)

        self.recipe = recipe

        self.setWindowTitle(
            "Editar receita" if recipe else "Nova receita"
        )

        self.setMinimumSize(500, 600)

        layout = QVBoxLayout(self)

        # Nome
        layout.addWidget(QLabel("Nome da receita:"))

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Ex.: Lasanha")

        layout.addWidget(self.name_input)

        # Categoria
        layout.addWidget(QLabel("Categoria:"))

        self.category_input = QComboBox()
        self.category_input.addItems(RECIPE_CATEGORIES)

        layout.addWidget(self.category_input)

        # Ingredientes
        layout.addWidget(QLabel("Ingredientes:"))

        self.ingredients_input = QTextEdit()
        self.ingredients_input.setPlaceholderText(
            "Lista os ingredientes e respetivas quantidades..."
        )

        layout.addWidget(self.ingredients_input)

        # Preparação
        layout.addWidget(QLabel("Preparação:"))

        self.preparation_input = QTextEdit()
        self.preparation_input.setPlaceholderText(
            "Descreve os passos da preparação..."
        )

        layout.addWidget(self.preparation_input)

        # Tempo e doses
        info_layout = QHBoxLayout()

        time_layout = QVBoxLayout()
        time_layout.addWidget(
            QLabel("Tempo de preparação:")
        )

        self.prep_time_input = QSpinBox()
        self.prep_time_input.setRange(0, 1440)
        self.prep_time_input.setSuffix(" minutos")
        self.prep_time_input.setSpecialValueText(
            "Não indicado"
        )

        time_layout.addWidget(self.prep_time_input)

        servings_layout = QVBoxLayout()
        servings_layout.addWidget(
            QLabel("Número de doses:")
        )

        self.servings_input = QSpinBox()
        self.servings_input.setRange(0, 100)
        self.servings_input.setSpecialValueText(
            "Não indicado"
        )

        servings_layout.addWidget(self.servings_input)

        info_layout.addLayout(time_layout)
        info_layout.addLayout(servings_layout)

        layout.addLayout(info_layout)

        # Notas
        layout.addWidget(QLabel("Notas:"))

        self.notes_input = QTextEdit()
        self.notes_input.setMaximumHeight(100)

        layout.addWidget(self.notes_input)

        # Botões
        buttons = QDialogButtonBox()

        save_button = buttons.addButton(
            "Guardar",
            QDialogButtonBox.ButtonRole.AcceptRole,
        )

        cancel_button = buttons.addButton(
            "Cancelar",
            QDialogButtonBox.ButtonRole.RejectRole,
        )

        save_button.clicked.connect(self.validate_and_accept)
        cancel_button.clicked.connect(self.reject)

        layout.addWidget(buttons)

        if recipe:
            self.load_recipe(recipe)

    def load_recipe(self, recipe):
        (
            _,
            name,
            category,
            ingredients,
            preparation,
            prep_time_minutes,
            servings,
            notes,
            photo_path,
        ) = recipe

        self.name_input.setText(name)

        category_index = self.category_input.findText(category)

        if category_index >= 0:
            self.category_input.setCurrentIndex(
                category_index
            )

        self.ingredients_input.setPlainText(ingredients)
        self.preparation_input.setPlainText(preparation)

        self.prep_time_input.setValue(
            prep_time_minutes or 0
        )

        self.servings_input.setValue(
            servings or 0
        )

        self.notes_input.setPlainText(notes or "")

    def validate_and_accept(self):
        name = self.name_input.text().strip()
        ingredients = self.ingredients_input.toPlainText().strip()
        preparation = self.preparation_input.toPlainText().strip()

        if not name:
            QMessageBox.warning(
                self,
                "Nome obrigatório",
                "Introduz o nome da receita.",
            )
            return

        if not ingredients:
            QMessageBox.warning(
                self,
                "Ingredientes obrigatórios",
                "Introduz os ingredientes da receita.",
            )
            return

        if not preparation:
            QMessageBox.warning(
                self,
                "Preparação obrigatória",
                "Introduz os passos da preparação.",
            )
            return

        self.accept()

    def get_data(self):
        prep_time = self.prep_time_input.value()
        servings = self.servings_input.value()

        return (
            self.name_input.text().strip(),
            self.category_input.currentText(),
            self.ingredients_input.toPlainText().strip(),
            self.preparation_input.toPlainText().strip(),
            prep_time if prep_time > 0 else None,
            servings if servings > 0 else None,
            self.notes_input.toPlainText().strip(),
        )


class RecipeDetailsDialog(QDialog):
    def __init__(self, parent, recipe):
        super().__init__(parent)

        self.setWindowTitle(recipe[1])
        self.setMinimumSize(500, 600)

        layout = QVBoxLayout(self)

        (
            _,
            name,
            category,
            ingredients,
            preparation,
            prep_time_minutes,
            servings,
            notes,
            photo_path,
        ) = recipe

        title = QLabel(name)
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        layout.addWidget(title)

        information = []

        information.append(f"Categoria: {category}")

        if prep_time_minutes:
            information.append(
                f"Tempo de preparação: {prep_time_minutes} minutos"
            )

        if servings:
            information.append(f"Doses: {servings}")

        info_label = QLabel(" | ".join(information))
        layout.addWidget(info_label)

        layout.addSpacing(10)

        layout.addWidget(QLabel("Ingredientes:"))

        ingredients_text = QTextEdit()
        ingredients_text.setReadOnly(True)
        ingredients_text.setPlainText(ingredients)

        layout.addWidget(ingredients_text)

        layout.addWidget(QLabel("Preparação:"))

        preparation_text = QTextEdit()
        preparation_text.setReadOnly(True)
        preparation_text.setPlainText(preparation)

        layout.addWidget(preparation_text)

        if notes:
            layout.addWidget(QLabel("Notas:"))

            notes_text = QTextEdit()
            notes_text.setReadOnly(True)
            notes_text.setMaximumHeight(100)
            notes_text.setPlainText(notes)

            layout.addWidget(notes_text)

        close_button = QPushButton("Fechar")
        close_button.clicked.connect(self.accept)

        layout.addWidget(close_button)


class RecipesPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        # Título
        title = QLabel("Lista de Receitas")
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        description = QLabel(
            "Guarda e organiza as tuas receitas."
        )

        layout.addWidget(title)
        layout.addWidget(description)

        layout.addSpacing(12)

        # Pesquisa e botão adicionar
        top_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Pesquisar receita..."
        )

        self.search_input.textChanged.connect(
            self.refresh_recipes
        )

        add_button = QPushButton("Adicionar receita")
        add_button.clicked.connect(self.add_recipe)

        top_layout.addWidget(self.search_input)
        top_layout.addWidget(add_button)

        layout.addLayout(top_layout)

        layout.addSpacing(12)

        layout.addWidget(QLabel("Receitas registadas"))

        # Tabela
        self.recipe_table = QTableWidget()

        self.recipe_table.setColumnCount(5)

        self.recipe_table.setHorizontalHeaderLabels(
            [
                "Nome",
                "Categoria",
                "Tempo",
                "Doses",
                "Ações",
            ]
        )

        self.recipe_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.recipe_table.verticalHeader().setVisible(False)

        self.recipe_table.setSelectionMode(
            QTableWidget.SelectionMode.NoSelection
        )

        header = self.recipe_table.horizontalHeader()

        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Stretch,
        )

        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        header.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        header.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        header.setSectionResizeMode(
            4,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        layout.addWidget(self.recipe_table)

        self.refresh_recipes()

    # --------------------------------------------------
    # LOAD / REFRESH
    # --------------------------------------------------

    def refresh_recipes(self):
        recipes = database.get_recipes()

        search_text = (
            self.search_input.text().strip().lower()
        )

        if search_text:
            recipes = [
                recipe
                for recipe in recipes
                if search_text in recipe[1].lower()
            ]

        self.recipe_table.setRowCount(len(recipes))

        for row, recipe in enumerate(recipes):
            (
                recipe_id,
                name,
                category,
                ingredients,
                preparation,
                prep_time_minutes,
                servings,
                notes,
                photo_path,
            ) = recipe

            self.recipe_table.setItem(
                row,
                0,
                QTableWidgetItem(name),
            )

            self.recipe_table.setItem(
                row,
                1,
                QTableWidgetItem(category),
            )

            time_text = (
                f"{prep_time_minutes} min"
                if prep_time_minutes
                else "-"
            )

            servings_text = (
                str(servings)
                if servings
                else "-"
            )

            self.recipe_table.setItem(
                row,
                2,
                QTableWidgetItem(time_text),
            )

            self.recipe_table.setItem(
                row,
                3,
                QTableWidgetItem(servings_text),
            )

            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)

            actions_layout.setContentsMargins(
                2, 2, 2, 2
            )

            view_button = QPushButton("Ver")
            edit_button = QPushButton("Editar")
            delete_button = QPushButton("Eliminar")

            view_button.clicked.connect(
                lambda checked=False, rid=recipe_id:
                self.view_recipe(rid)
            )

            edit_button.clicked.connect(
                lambda checked=False, rid=recipe_id:
                self.edit_recipe(rid)
            )

            delete_button.clicked.connect(
                lambda checked=False, rid=recipe_id:
                self.delete_recipe(rid)
            )

            actions_layout.addWidget(view_button)
            actions_layout.addWidget(edit_button)
            actions_layout.addWidget(delete_button)

            self.recipe_table.setCellWidget(
                row,
                4,
                actions_widget,
            )

    # --------------------------------------------------
    # ADD
    # --------------------------------------------------

    def add_recipe(self):
        dialog = RecipeDialog(self)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        database.add_recipe(*data)

        self.refresh_recipes()

    # --------------------------------------------------
    # VIEW
    # --------------------------------------------------

    def view_recipe(self, recipe_id):
        recipe = database.get_recipe(recipe_id)

        if recipe is None:
            return

        dialog = RecipeDetailsDialog(
            self,
            recipe,
        )

        dialog.exec()

    # --------------------------------------------------
    # EDIT
    # --------------------------------------------------

    def edit_recipe(self, recipe_id):
        recipe = database.get_recipe(recipe_id)

        if recipe is None:
            return

        dialog = RecipeDialog(
            self,
            recipe,
        )

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        database.update_recipe(
            recipe_id,
            *data,
        )

        self.refresh_recipes()

    # --------------------------------------------------
    # DELETE
    # --------------------------------------------------

    def delete_recipe(self, recipe_id):
        answer = QMessageBox.question(
            self,
            "Confirmar eliminação",
            "Tens a certeza de que queres eliminar esta receita?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        database.delete_recipe(recipe_id)

        self.refresh_recipes()
