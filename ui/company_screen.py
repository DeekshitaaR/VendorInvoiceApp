from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QTableWidget, QTableWidgetItem,
    QLineEdit, QPushButton, QFormLayout, QGroupBox, QAbstractItemView,
    QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt, QEvent
from database.db_manager import DatabaseManager


class CompanyScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.db = DatabaseManager()
        self.selected_company_id = None

        layout = QVBoxLayout()

        # ---------- Action Buttons ----------
        button_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add")
        self.update_btn = QPushButton("Update")
        self.delete_btn = QPushButton("Delete")

        for btn in [self.add_btn, self.update_btn, self.delete_btn]:
            btn.setFixedWidth(90)

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.update_btn)
        button_layout.addWidget(self.delete_btn)
        layout.addLayout(button_layout)

        self.add_btn.clicked.connect(self.enable_add_mode)
        self.update_btn.clicked.connect(self.enable_update_mode)
        self.delete_btn.clicked.connect(self.delete_company)

        # Title
        title = QLabel("Companies")
        title.setStyleSheet("font-size:18px; font-weight:bold;")
        layout.addWidget(title)

        # ----------- Company Table --------------
        self.company_table = QTableWidget()
        self.company_table.verticalHeader().setVisible(False)
        self.company_table.setColumnCount(9)
        self.company_table.setHorizontalHeaderLabels([
            "S.No", "ID", "Company Name", "Contact Person", "Email",
            "Contact Number", "GST Number", "PAN Number", "Address"
        ])
        self.company_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.company_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.company_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.company_table.setSelectionMode(QAbstractItemView.SingleSelection)
        layout.addWidget(self.company_table)
        self.company_table.cellClicked.connect(self.load_selected_company)

        # ----------- Company Form (Hidden initially) --------------
        self.form_group = QGroupBox()
        self.form_group.hide()
        form_layout = QFormLayout()
        self.company_name_input = QLineEdit()
        self.contact_person_input = QLineEdit()
        self.email_input = QLineEdit()
        self.contact_input = QLineEdit()
        self.gst_input = QLineEdit()
        self.pan_input = QLineEdit()
        self.address_input = QLineEdit()
        form_layout.addRow("Company Name:", self.company_name_input)
        form_layout.addRow("Contact Person:", self.contact_person_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Contact Number:", self.contact_input)
        form_layout.addRow("GST Number:", self.gst_input)
        form_layout.addRow("PAN Number:", self.pan_input)
        form_layout.addRow("Address:", self.address_input)

        self.save_btn = QPushButton("Save")
        self.update_save_btn = QPushButton("Update")
        self.save_btn.clicked.connect(self.save_company)
        self.update_save_btn.clicked.connect(self.update_company)

        form_layout.addWidget(self.save_btn)
        form_layout.addWidget(self.update_save_btn)
        self.form_group.setLayout(form_layout)
        layout.addWidget(self.form_group)

        self.setLayout(layout)

        self.update_save_btn.hide()  # Hide update button initially

        self.setStyleSheet("""
        QGroupBox { font-weight: bold; border: 1px solid #cccccc; border-radius: 5px; padding: 8px; }
        QPushButton { background-color: #2E86C1; color: white; padding: 6px; border-radius: 4px; }
        QPushButton:hover { background-color: #1B4F72; }
        """)

        self.load_companies()
        self.company_table.setFocusPolicy(Qt.NoFocus)  # disables blue focus rectangle
        self.company_table.viewport().installEventFilter(self)
    # ---------------- Table / Form -----------------
    def eventFilter(self, source, event):
        if source is self.company_table.viewport() and event.type() == QEvent.MouseButtonPress:
            index = self.company_table.indexAt(event.pos())
            if not index.isValid():
                self.company_table.clearSelection()
        return super().eventFilter(source, event)

    def load_selected_company(self, row, column):
        self.selected_company_id = int(self.company_table.item(row, 1).text())
        self.company_name_input.setText(self.company_table.item(row, 2).text())
        self.contact_person_input.setText(self.company_table.item(row, 3).text())
        self.email_input.setText(self.company_table.item(row, 4).text())
        self.contact_input.setText(self.company_table.item(row, 5).text())
        self.gst_input.setText(self.company_table.item(row, 6).text())
        self.pan_input.setText(self.company_table.item(row, 7).text())
        self.address_input.setText(self.company_table.item(row, 8).text())

    def enable_add_mode(self):
        self.selected_company_id = None
        self.form_group.setTitle("Add New Company")
        self.form_group.show()
        self.save_btn.show()
        self.update_save_btn.hide()
        self.clear_form()

    def enable_update_mode(self):
        if not self.selected_company_id:
            QMessageBox.warning(self, "Select Company", "Please select a company to update.")
            return
        self.form_group.setTitle("Update Company")
        self.form_group.show()
        self.save_btn.hide()
        self.update_save_btn.show()

    def delete_company(self):
        if not self.selected_company_id:
            QMessageBox.warning(self, "Select Company", "Please select a company to delete.")
            return

        reply = QMessageBox.question(
            self, 'Confirm Delete',
            "Are you sure you want to delete this company?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            conn = self.db.connect()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM companies WHERE id=?", (self.selected_company_id,))
            conn.commit()
            conn.close()
            self.selected_company_id = None
            self.load_companies()

    def clear_form(self):
        self.company_name_input.clear()
        self.contact_person_input.clear()
        self.email_input.clear()
        self.contact_input.clear()
        self.gst_input.clear()
        self.pan_input.clear()
        self.address_input.clear()

    def load_companies(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, company_name, contact_person, email, contact_number, gst_number, pan_number, address FROM companies")
        result = cursor.fetchall()
        self.company_table.setRowCount(0)
        for row_index, row_data in enumerate(result):
            self.company_table.insertRow(row_index)
            self.company_table.setItem(row_index, 0, QTableWidgetItem(str(row_index + 1)))  # S.No
            for col_index, value in enumerate(row_data):
                self.company_table.setItem(row_index, col_index + 1, QTableWidgetItem(str(value)))
        conn.close()
        self.company_table.clearSelection()
        self.form_group.hide()  # Hide form after load

    # ---------------- Save / Update -----------------
    def save_company(self):
        name = self.company_name_input.text().strip()
        contact_person = self.contact_person_input.text().strip()
        email = self.email_input.text().strip()
        contact = self.contact_input.text().strip()
        gst = self.gst_input.text().strip()
        pan = self.pan_input.text().strip()
        address = self.address_input.text().strip()
        if not name:
            QMessageBox.warning(self, "Input Error", "Company Name cannot be empty.")
            return
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO companies
            (company_name, contact_person, email, contact_number, gst_number, pan_number, address)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, contact_person, email, contact, gst, pan, address))
        conn.commit()
        conn.close()
        self.clear_form()
        self.form_group.hide()
        self.load_companies()

    def update_company(self):
        if not self.selected_company_id:
            return
        name = self.company_name_input.text().strip()
        contact_person = self.contact_person_input.text().strip()
        email = self.email_input.text().strip()
        contact = self.contact_input.text().strip()
        gst = self.gst_input.text().strip()
        pan = self.pan_input.text().strip()
        address = self.address_input.text().strip()
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE companies SET
                company_name=?, contact_person=?, email=?, contact_number=?,
                gst_number=?, pan_number=?, address=?
            WHERE id=?
        """, (name, contact_person, email, contact, gst, pan, address, self.selected_company_id))
        conn.commit()
        conn.close()
        self.clear_form()
        self.form_group.hide()
        self.load_companies()
