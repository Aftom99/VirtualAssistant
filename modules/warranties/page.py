from datetime import date, datetime
import calendar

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
    QDateEdit,
    QSpinBox,
    QMessageBox,
    QDialog,
    QDialogButtonBox,
)

from PySide6.QtGui import QColor, QFont
from PySide6.QtCore import QDate

from app import database


def calculate_expiry_date(
    purchase_date: date,
    warranty_years: int,
) -> date:
    """
    Calculate the warranty expiry date by adding the warranty length
    to the purchase date.
    """
    try:
        return purchase_date.replace(
            year=purchase_date.year + warranty_years
        )
    except ValueError:
        # Handles 29 February when the target year is not a leap year.
        return purchase_date.replace(
            year=purchase_date.year + warranty_years,
            day=28,
        )

def add_months(start_date: date, months: int) -> date:
    """Return a date a given number of calendar months after start_date."""

    month_index = start_date.month - 1 + months

    year = start_date.year + month_index // 12
    month = month_index % 12 + 1

    # If the target month is shorter, use its last day.
    day = min(
        start_date.day,
        calendar.monthrange(year, month)[1],
    )

    return date(year, month, day)

def format_time_remaining(
    today: date,
    expiry_date: date,
) -> str:
    """Return the remaining time as years, months and days."""

    if expiry_date < today:
        return "Expirada"

    years = expiry_date.year - today.year
    months = expiry_date.month - today.month
    days = expiry_date.day - today.day

    if days < 0:
        months -= 1

        # Borrow the number of days in the previous month.
        previous_month = expiry_date.month - 1 or 12

        previous_year = (
            expiry_date.year
            if expiry_date.month > 1
            else expiry_date.year - 1
        )

        days += calendar.monthrange(
            previous_year,
            previous_month,
        )[1]

    if months < 0:
        years -= 1
        months += 12

    return f"{years}y {months}m {days}d restantes"

class SortableTableItem(QTableWidgetItem):
    """
    QTableWidgetItem that can store a separate value used for sorting.

    The text shown to the user can therefore be different from the
    value used when sorting.
    """

    def __init__(self, text="", sort_value=None):
        super().__init__(text)
        self.sort_value = sort_value

    def __lt__(self, other):
        if isinstance(other, SortableTableItem):
            return self.sort_value < other.sort_value

        return super().__lt__(other)


class WarrantiesPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        # --------------------------------------------------
        # Title
        # --------------------------------------------------

        title = QLabel("Gestor de Garantias")
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        description = QLabel(
            "Regista os produtos que compraste e acompanha as suas garantias."
        )

        # --------------------------------------------------
        # Add warranty form
        # --------------------------------------------------

        self.product_input = QLineEdit()
        self.product_input.setPlaceholderText(
            "Nome do produto"
        )

        self.purchase_date_input = QDateEdit()
        self.purchase_date_input.setCalendarPopup(True)
        self.purchase_date_input.setDisplayFormat(
            "dd/MM/yyyy"
        )
        self.purchase_date_input.setDate(
            QDate.currentDate()
        )

        self.warranty_years_input = QSpinBox()
        self.warranty_years_input.setRange(0, 50)
        self.warranty_years_input.setValue(2)
        self.warranty_years_input.setSuffix(
            " anos"
        )

        form_row = QHBoxLayout()

        form_row.addWidget(
            self.product_input,
            3,
        )

        form_row.addWidget(
            self.purchase_date_input,
            2,
        )

        form_row.addWidget(
            self.warranty_years_input,
            1,
        )

        add_button = QPushButton(
            "Adicionar garantia"
        )

        add_button.clicked.connect(
            self.save_warranty
        )

        # --------------------------------------------------
        # Warranty table
        # --------------------------------------------------

        self.warranty_table = QTableWidget()

        self.warranty_table.setColumnCount(6)

        self.warranty_table.setHorizontalHeaderLabels(
            [
                "Produto",
                "Compra",
                "Garantia",
                "Expira",
                "Tempo restante",
                "Ações",
            ]
        )

        # Disable editing directly inside the table.
        self.warranty_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        # Hide the row numbers on the left side.
        self.warranty_table.verticalHeader().setVisible(False)

        # Prevent cells from showing a selection highlight.
        self.warranty_table.setSelectionMode(
            QTableWidget.SelectionMode.NoSelection
        )

        # Allow sorting by clicking the headers.
        self.warranty_table.setSortingEnabled(True)

        # --------------------------------------------------
        # Table column sizes
        # --------------------------------------------------

        header = self.warranty_table.horizontalHeader()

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
            QHeaderView.ResizeMode.Stretch,
        )

        header.setSectionResizeMode(
            5,
            QHeaderView.ResizeMode.ResizeToContents,
        )

        # --------------------------------------------------
        # Layout
        # --------------------------------------------------

        layout.addWidget(title)
        layout.addWidget(description)

        layout.addSpacing(12)

        layout.addLayout(form_row)
        layout.addWidget(add_button)

        layout.addSpacing(16)

        layout.addWidget(
            QLabel("Produtos registados")
        )

        layout.addWidget(
            self.warranty_table
        )

        # --------------------------------------------------
        # Load warranties
        # --------------------------------------------------

        self.refresh_warranties()

    # ======================================================
    # ADD WARRANTY
    # ======================================================
    def save_warranty(self):

        product_name = (
            self.product_input.text().strip()
        )

        if not product_name:
            QMessageBox.warning(
                self,
                "Falta o nome",
                "Introduz o nome do produto antes de guardar.",
            )

            return

        purchase_date = (
            self.purchase_date_input
            .date()
            .toString("yyyy-MM-dd")
        )

        warranty_years = (
            self.warranty_years_input.value()
        )

        database.add_warranty(
            product_name,
            purchase_date,
            warranty_years,
        )

        self.product_input.clear()

        self.refresh_warranties()

    # ======================================================
    # DELETE WARRANTY
    # ======================================================
    def delete_warranty(self, warranty_id):

        answer = QMessageBox.question(
            self,
            "Confirmar eliminação",
            "Tens a certeza de que queres eliminar esta garantia?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        database.delete_warranty(warranty_id)

        self.refresh_warranties()

    # ======================================================
    # EDIT WARRANTY
    # ======================================================
    def edit_warranty(self, warranty_id):

        warranties = database.get_warranties()

        warranty = next(
            (
                item
                for item in warranties
                if item[0] == warranty_id
            ),
            None,
        )

        if warranty is None:
            return

        (
            _,
            product_name,
            purchase_date_text,
            warranty_years,
        ) = warranty

        # --------------------------------------------------
        # Create dialog
        # --------------------------------------------------

        dialog = QDialog(self)

        dialog.setWindowTitle(
            "Editar garantia"
        )

        dialog.setMinimumWidth(400)

        layout = QVBoxLayout(dialog)

        # --------------------------------------------------
        # Product name
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Produto:")
        )

        product_input = QLineEdit()

        product_input.setText(
            product_name
        )

        layout.addWidget(
            product_input
        )

        # --------------------------------------------------
        # Purchase date
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Data de compra:")
        )

        purchase_date_input = QDateEdit()

        purchase_date_input.setCalendarPopup(
            True
        )

        purchase_date_input.setDisplayFormat(
            "dd/MM/yyyy"
        )

        purchase_date_input.setDate(
            QDate.fromString(
                purchase_date_text,
                "yyyy-MM-dd",
            )
        )

        layout.addWidget(
            purchase_date_input
        )

        # --------------------------------------------------
        # Warranty duration
        # --------------------------------------------------

        layout.addWidget(
            QLabel("Duração da garantia:")
        )

        warranty_years_input = QSpinBox()

        warranty_years_input.setRange(
            0,
            50,
        )

        warranty_years_input.setValue(
            warranty_years
        )

        warranty_years_input.setSuffix(
            " anos"
        )

        layout.addWidget(
            warranty_years_input
        )

        layout.addSpacing(15)

        # --------------------------------------------------
        # Confirmation buttons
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

        save_button.clicked.connect(
            dialog.accept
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

        # --------------------------------------------------
        # Validate product name
        # --------------------------------------------------

        new_product_name = (
            product_input.text().strip()
        )

        if not new_product_name:

            QMessageBox.warning(
                self,
                "Nome inválido",
                "O nome do produto não pode estar vazio.",
            )

            return

        # --------------------------------------------------
        # Get new values
        # --------------------------------------------------

        new_purchase_date = (
            purchase_date_input
            .date()
            .toString("yyyy-MM-dd")
        )

        new_warranty_years = (
            warranty_years_input.value()
        )

        # --------------------------------------------------
        # Save changes
        # --------------------------------------------------

        database.update_warranty_field(
            warranty_id,
            "product_name",
            new_product_name,
        )

        database.update_warranty_field(
            warranty_id,
            "purchase_date",
            new_purchase_date,
        )

        database.update_warranty_field(
            warranty_id,
            "warranty_years",
            new_warranty_years,
        )

        self.refresh_warranties()

    # ======================================================
    # REFRESH TABLE
    # ======================================================    
    def refresh_warranties(self):
    # Temporarily disable sorting while rebuilding the table.
        self.warranty_table.setSortingEnabled(False)

        warranties = database.get_warranties()

        self.warranty_table.setRowCount(0)

        today = date.today()

        # Dates used to determine the warranty status colour.
        one_year_from_now = today.replace(year=today.year + 1)

        # Handle February 29 when the next year is not a leap year.
        if today.month == 2 and today.day == 29:
            one_year_from_now = date(today.year + 1, 2, 28)

        six_months_from_now = add_months(today, 6)

        for warranty in warranties:
            warranty_id, product_name, purchase_date_text, warranty_years = warranty

            # Convert the purchase date stored in the database into a date object.
            purchase_date = datetime.strptime(
                purchase_date_text,
                "%Y-%m-%d"
            ).date()

            # Calculate the warranty expiration date.
            expiry_date = calculate_expiry_date(
                purchase_date,
                warranty_years
            )

            # Calculate the remaining time.
            remaining_text = format_time_remaining(
                today,
                expiry_date
            )

            # Determine the colour based on the expiration date.
            if expiry_date > one_year_from_now:
                expiry_colour = "#11DB11"

            elif expiry_date > six_months_from_now:
                expiry_colour = "#DBF023"

            else:
                expiry_colour = "#FF3333"

            # Add a new row.
            row = self.warranty_table.rowCount()
            self.warranty_table.insertRow(row)

            # ---------------------------------------------------------
            # Produto
            # ---------------------------------------------------------

            product_item = SortableTableItem(
                product_name,
                sort_value=product_name.lower()
            )

            self.warranty_table.setItem(
                row,
                0,
                product_item
            )

            # ---------------------------------------------------------
            # Compra
            # ---------------------------------------------------------

            purchase_item = SortableTableItem(
                purchase_date.strftime("%d/%m/%Y"),
                sort_value=purchase_date
            )

            self.warranty_table.setItem(
                row,
                1,
                purchase_item
            )

            # ---------------------------------------------------------
            # Garantia
            # ---------------------------------------------------------

            warranty_item = SortableTableItem(
                f"{warranty_years} anos",
                sort_value=warranty_years
            )

            self.warranty_table.setItem(
                row,
                2,
                warranty_item
            )

            # ---------------------------------------------------------
            # Expira
            # ---------------------------------------------------------

            expiry_item = SortableTableItem( 
                expiry_date.strftime("%d/%m/%Y"), sort_value=expiry_date )
            
            self.warranty_table.setItem( row, 3, expiry_item )

            # ---------------------------------------------------------
            # Tempo restante
            # ---------------------------------------------------------

            remaining_item = SortableTableItem(
                remaining_text,
                sort_value=expiry_date
            )

            remaining_item.setForeground(
                QColor(expiry_colour)
            )

            remaining_item.setFont(
                QFont(
                    remaining_item.font().family(),
                    remaining_item.font().pointSize(),
                    QFont.Weight.Bold
                )
            )

            self.warranty_table.setItem(
                row,
                4,
                remaining_item
            )

            # ---------------------------------------------------------
            # Ações
            # ---------------------------------------------------------

            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)

            actions_layout.setContentsMargins(
                4,
                2,
                4,
                2
            )

            edit_button = QPushButton("Editar")
            delete_button = QPushButton("Apagar")

            edit_button.clicked.connect(
                lambda checked=False, warranty_id=warranty_id:
                    self.edit_warranty(warranty_id)
            )

            delete_button.clicked.connect(
                lambda checked=False, warranty_id=warranty_id:
                    self.delete_warranty(warranty_id)
            )

            actions_layout.addWidget(edit_button)
            actions_layout.addWidget(delete_button)

            self.warranty_table.setCellWidget(
                row,
                5,
                actions_widget
            )

        # Re-enable sorting after rebuilding the table.
        self.warranty_table.setSortingEnabled(True)
