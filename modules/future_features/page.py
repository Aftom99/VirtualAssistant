from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
    QDialog,
    QDialogButtonBox,
    QLineEdit,
    QTextEdit,
    QComboBox,
)

from PySide6.QtCore import Qt

from app import database


class FutureFeaturesPage(QWidget):

    def __init__(self):
        super().__init__()

        # Pages where future features can belong.
        self.available_pages = [
            "Global",
            "Início",
            "Calendário",
            "Garantias",
        ]

        layout = QVBoxLayout(self)

        # --------------------------------------------------
        # Title
        # --------------------------------------------------

        title = QLabel("Funcionalidades futuras")

        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        description = QLabel(
            "Guarda ideias e funcionalidades que poderás adicionar "
            "ao assistente no futuro."
        )

        # --------------------------------------------------
        # Add button
        # --------------------------------------------------

        add_button = QPushButton(
            "Adicionar funcionalidade"
        )

        add_button.clicked.connect(
            self.add_feature
        )

        # --------------------------------------------------
        # Future features table
        # --------------------------------------------------

        self.feature_table = QTableWidget()

        self.feature_table.setColumnCount(4)

        self.feature_table.setHorizontalHeaderLabels(
            [
                "Funcionalidade",
                "Página",
                "Descrição",
                "Ações",
            ]
        )

        # Disable direct editing.
        self.feature_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        # Hide row numbers.
        self.feature_table.verticalHeader().setVisible(False)

        # Prevent selection highlight.
        self.feature_table.setSelectionMode(
            QTableWidget.SelectionMode.NoSelection
        )

        # --------------------------------------------------
        # Column sizes
        # --------------------------------------------------

        header = self.feature_table.horizontalHeader()

        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        header.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.Stretch,
        )

        header.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        # --------------------------------------------------
        # Layout
        # --------------------------------------------------

        layout.addWidget(title)
        layout.addWidget(description)

        layout.addSpacing(12)

        layout.addWidget(add_button)

        layout.addSpacing(16)

        layout.addWidget(
            self.feature_table
        )

        # --------------------------------------------------
        # Load features
        # --------------------------------------------------

        self.refresh_features()

    # ======================================================
    # REFRESH TABLE
    # ======================================================

    def refresh_features(self):

        features = database.get_future_features()

        self.feature_table.setRowCount(0)

        for feature in features:

            (
                feature_id,
                feature_name,
                feature_description,
                target_page,
            ) = feature

            row = self.feature_table.rowCount()

            self.feature_table.insertRow(row)

            # --------------------------------------------------
            # Feature name
            # --------------------------------------------------

            name_item = QTableWidgetItem(
                feature_name
            )

            self.feature_table.setItem(
                row,
                0,
                name_item
            )

            # --------------------------------------------------
            # Target page
            # --------------------------------------------------

            page_item = QTableWidgetItem(
                target_page
            )

            self.feature_table.setItem(
                row,
                1,
                page_item
            )

            # --------------------------------------------------
            # Description
            # --------------------------------------------------

            description_item = QTableWidgetItem(
                feature_description
            )

            description_item.setTextAlignment(
                Qt.AlignmentFlag.AlignTop
                | Qt.AlignmentFlag.AlignLeft
            )

            self.feature_table.setItem(
                row,
                2,
                description_item
            )

            # --------------------------------------------------
            # Actions
            # --------------------------------------------------

            actions_widget = QWidget()

            actions_layout = QHBoxLayout(
                actions_widget
            )

            actions_layout.setContentsMargins(
                4,
                2,
                4,
                2
            )

            edit_button = QPushButton(
                "Editar"
            )

            delete_button = QPushButton(
                "Apagar"
            )

            edit_button.clicked.connect(
                lambda checked=False, feature_id=feature_id:
                    self.edit_feature(feature_id)
            )

            delete_button.clicked.connect(
                lambda checked=False, feature_id=feature_id:
                    self.delete_feature(feature_id)
            )

            actions_layout.addWidget(
                edit_button
            )

            actions_layout.addWidget(
                delete_button
            )

            self.feature_table.setCellWidget(
                row,
                3,
                actions_widget
            )

    # ======================================================
    # ADD FEATURE
    # ======================================================

    def add_feature(self):

        dialog = QDialog(self)

        dialog.setWindowTitle(
            "Adicionar funcionalidade"
        )

        dialog.setMinimumWidth(450)

        layout = QVBoxLayout(dialog)

        # --------------------------------------------------
        # Feature name
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Funcionalidade:")
        )

        name_input = QLineEdit()

        name_input.setPlaceholderText(
            "Ex: Notificações"
        )

        layout.addWidget(
            name_input
        )

        # --------------------------------------------------
        # Target page
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Página:")
        )

        page_input = QComboBox()

        page_input.addItems(
            self.available_pages
        )

        layout.addWidget(
            page_input
        )

        # --------------------------------------------------
        # Description
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Descrição:")
        )

        description_input = QTextEdit()

        description_input.setPlaceholderText(
            "Descreve brevemente esta funcionalidade."
        )

        description_input.setMinimumHeight(
            100
        )

        layout.addWidget(
            description_input
        )

        # --------------------------------------------------
        # Buttons
        # --------------------------------------------------

        buttons = QDialogButtonBox()

        save_button = buttons.addButton(
            "Guardar",
            QDialogButtonBox.ButtonRole.AcceptRole,
        )

        cancel_button = buttons.addButton(
            "Cancelar",
            QDialogButtonBox.ButtonRole.RejectRole,
        )

        # --------------------------------------------------
        # Save validation
        # --------------------------------------------------

        def save_feature():

            feature_name = (
                name_input.text().strip()
            )

            feature_description = (
                description_input
                .toPlainText()
                .strip()
            )

            target_page = page_input.currentText()

            if not feature_name:

                QMessageBox.warning(
                    dialog,
                    "Nome inválido",
                    "Introduz o nome da funcionalidade.",
                )

                name_input.setFocus()

                return

            if not feature_description:

                QMessageBox.warning(
                    dialog,
                    "Descrição inválida",
                    "Introduz uma descrição.",
                )

                description_input.setFocus()

                return

            database.add_future_feature(
                feature_name,
                feature_description,
                target_page,
            )

            dialog.accept()

        save_button.clicked.connect(
            save_feature
        )

        cancel_button.clicked.connect(
            dialog.reject
        )

        layout.addWidget(
            buttons
        )

        # --------------------------------------------------
        # Show dialog
        # --------------------------------------------------

        if (
            dialog.exec()
            != QDialog.DialogCode.Accepted
        ):
            return

        self.refresh_features()

    # ======================================================
    # EDIT FEATURE
    # ======================================================

    def edit_feature(self, feature_id):

        features = database.get_future_features()

        feature = next(
            (
                item
                for item in features
                if item[0] == feature_id
            ),
            None,
        )

        if feature is None:
            return

        (
            _,
            feature_name,
            feature_description,
            target_page,
        ) = feature

        dialog = QDialog(self)

        dialog.setWindowTitle(
            "Editar funcionalidade"
        )

        dialog.setMinimumWidth(450)

        layout = QVBoxLayout(dialog)

        # --------------------------------------------------
        # Feature name
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Funcionalidade:")
        )

        name_input = QLineEdit()

        name_input.setText(
            feature_name
        )

        layout.addWidget(
            name_input
        )

        # --------------------------------------------------
        # Target page
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Página:")
        )

        page_input = QComboBox()

        page_input.addItems(
            self.available_pages
        )

        current_page_index = page_input.findText(
            target_page
        )

        if current_page_index >= 0:
            page_input.setCurrentIndex(
                current_page_index
            )

        layout.addWidget(
            page_input
        )

        # --------------------------------------------------
        # Description
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Descrição:")
        )

        description_input = QTextEdit()

        description_input.setPlainText(
            feature_description
        )

        description_input.setMinimumHeight(
            100
        )

        layout.addWidget(
            description_input
        )

        # --------------------------------------------------
        # Buttons
        # --------------------------------------------------

        buttons = QDialogButtonBox()

        save_button = buttons.addButton(
            "Guardar",
            QDialogButtonBox.ButtonRole.AcceptRole,
        )

        cancel_button = buttons.addButton(
            "Cancelar",
            QDialogButtonBox.ButtonRole.RejectRole,
        )

        # --------------------------------------------------
        # Save validation
        # --------------------------------------------------

        def save_changes():

            new_feature_name = (
                name_input.text().strip()
            )

            new_description = (
                description_input
                .toPlainText()
                .strip()
            )

            new_target_page = (
                page_input.currentText()
            )

            if not new_feature_name:

                QMessageBox.warning(
                    dialog,
                    "Nome inválido",
                    "O nome da funcionalidade não pode estar vazio.",
                )

                name_input.setFocus()

                return

            if not new_description:

                QMessageBox.warning(
                    dialog,
                    "Descrição inválida",
                    "A descrição não pode estar vazia.",
                )

                description_input.setFocus()

                return

            database.update_future_feature(
                feature_id,
                new_feature_name,
                new_description,
                new_target_page,
            )

            dialog.accept()

        save_button.clicked.connect(
            save_changes
        )

        cancel_button.clicked.connect(
            dialog.reject
        )

        layout.addWidget(
            buttons
        )

        # --------------------------------------------------
        # Show dialog
        # --------------------------------------------------

        if (
            dialog.exec()
            != QDialog.DialogCode.Accepted
        ):
            return

        self.refresh_features()

    # ======================================================
    # DELETE FEATURE
    # ======================================================

    def delete_feature(self, feature_id):

        answer = QMessageBox.question(
            self,
            "Confirmar eliminação",
            "Tens a certeza de que queres eliminar esta funcionalidade?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if (
            answer
            != QMessageBox.StandardButton.Yes
        ):
            return

        database.delete_future_feature(
            feature_id
        )

        self.refresh_features()
