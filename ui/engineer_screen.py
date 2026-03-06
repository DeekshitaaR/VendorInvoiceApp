from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QPushButton,
    QFormLayout,
    QGroupBox,
    QAbstractItemView,
    QHeaderView,
    QMessageBox
)
from PySide6.QtCore import Qt, QEvent
from database.db_manager import DatabaseManager


class EngineerScreen(QWidget):

    def __init__(self):
        super().__init__()

        self.db = DatabaseManager()
        self.selected_engineer_id = None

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
        self.delete_btn.clicked.connect(self.delete_engineer)

        # ---------- Engineer Table ----------
        self.engineer_table = QTableWidget()
        self.engineer_table.verticalHeader().setVisible(False)
        self.engineer_table.setColumnCount(4)

        self.engineer_table.setHorizontalHeaderLabels([
            "S.No", "ID", "Engineer Name", "Contact Number"
        ])

        self.engineer_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.engineer_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.engineer_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.engineer_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.engineer_table.setFocusPolicy(Qt.NoFocus)

        self.engineer_table.viewport().installEventFilter(self)
        self.update_btn.clicked.connect(self.load_selected_engineer)

        layout.addWidget(self.engineer_table)

        # ---------- Engineer Form ----------
        self.form_group = QGroupBox("Engineer Details")
        self.form_group.setVisible(False)

        form_layout = QFormLayout()

        self.name_input = QLineEdit()
        self.contact_input = QLineEdit()

        form_layout.addRow("Engineer Name:", self.name_input)
        form_layout.addRow("Contact Number:", self.contact_input)

        self.save_btn = QPushButton("Save")
        self.save_btn.clicked.connect(self.save_engineer)

        form_layout.addWidget(self.save_btn)

        self.form_group.setLayout(form_layout)
        layout.addWidget(self.form_group)

        self.setLayout(layout)

        self.load_engineers()

    # ---------- Clear Blue Selection ----------
    def eventFilter(self, source, event):
        if source is self.engineer_table.viewport() and event.type() == QEvent.MouseButtonPress:
            index = self.engineer_table.indexAt(event.pos())
            if not index.isValid():
                self.engineer_table.clearSelection()

        return super().eventFilter(source, event)

    # ---------- Load Engineers ----------
    def load_engineers(self):

        conn = self.db.connect()
        cursor = conn.cursor()

        cursor.execute("SELECT id, engineer_name, contact_number FROM engineers")
        result = cursor.fetchall()

        self.engineer_table.setRowCount(0)

        for row_index, row_data in enumerate(result):

            self.engineer_table.insertRow(row_index)

            # UI Serial Number
            self.engineer_table.setItem(row_index, 0, QTableWidgetItem(str(row_index + 1)))

            # Database Values
            self.engineer_table.setItem(row_index, 1, QTableWidgetItem(str(row_data[0])))
            self.engineer_table.setItem(row_index, 2, QTableWidgetItem(row_data[1]))
            self.engineer_table.setItem(row_index, 3, QTableWidgetItem(row_data[2] or ""))

        conn.close()

        self.engineer_table.clearSelection()
        self.form_group.setVisible(False)

    # ---------- Row Selection ----------
    # def load_selected_engineer(self, row, column):

    #     self.selected_engineer_id = int(self.engineer_table.item(row, 1).text())

    #     self.name_input.setText(self.engineer_table.item(row, 2).text())
    #     self.contact_input.setText(self.engineer_table.item(row, 3).text())

    #     self.form_group.setVisible(True)
    #     self.save_btn.setText("Update")

    def load_selected_engineer(self):
        row = self.engineer_table.currentRow()

        if row < 0:
            QMessageBox.warning(self, "Select Engineer", "Please select an engineer to update.")
            return

        self.selected_engineer_id = int(self.engineer_table.item(row, 1).text())

        self.name_input.setText(self.engineer_table.item(row, 2).text())
        self.contact_input.setText(self.engineer_table.item(row, 3).text())

        self.form_group.setVisible(True)
        self.save_btn.setText("Update")


    # ---------- Add Mode ----------
    def enable_add_mode(self):

        self.selected_engineer_id = None

        self.name_input.clear()
        self.contact_input.clear()

        self.form_group.setVisible(True)
        self.save_btn.setText("Save")

    # ---------- Update Mode ----------
    def enable_update_mode(self):

        if not self.selected_engineer_id:
            return

        self.form_group.setVisible(True)
        self.save_btn.setText("Update")

    # ---------- Save / Update ----------
    def save_engineer(self):

        name = self.name_input.text()
        contact = self.contact_input.text()

        if name.strip() == "":
            return

        conn = self.db.connect()
        cursor = conn.cursor()

        if self.selected_engineer_id:

            cursor.execute("""
                UPDATE engineers
                SET engineer_name=?, contact_number=?
                WHERE id=?
            """, (name, contact, self.selected_engineer_id))

        else:

            cursor.execute("""
                INSERT INTO engineers (engineer_name, contact_number)
                VALUES (?, ?)
            """, (name, contact))

        conn.commit()
        conn.close()

        self.name_input.clear()
        self.contact_input.clear()

        self.selected_engineer_id = None
        self.form_group.setVisible(False)

        self.load_engineers()

    # ---------- Delete ----------
    def delete_engineer(self):

        if not self.selected_engineer_id:
            return

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this engineer?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:

            conn = self.db.connect()
            cursor = conn.cursor()

            cursor.execute("DELETE FROM engineers WHERE id=?", (self.selected_engineer_id,))

            conn.commit()
            conn.close()

            self.selected_engineer_id = None
            self.form_group.setVisible(False)

            self.load_engineers()
