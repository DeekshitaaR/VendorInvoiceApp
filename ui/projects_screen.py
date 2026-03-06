from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
)
from PySide6.QtCore import Qt
from database.db_manager import DatabaseManager

class ProjectsScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.db = DatabaseManager()

        layout = QVBoxLayout()

        title = QLabel("Projects Overview")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        layout.addWidget(title)

        # Projects Table
        self.projects_table = QTableWidget()
        self.projects_table.setColumnCount(3)
        self.projects_table.setHorizontalHeaderLabels(["Project Name", "Invoices Count", "Total Revenue"])
        self.projects_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.projects_table.verticalHeader().setVisible(False)
        self.projects_table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.projects_table)

        self.setLayout(layout)

        self.load_projects()

    def load_projects(self):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            SELECT project, COUNT(*) as invoice_count, SUM(total_amount) as total_revenue
            FROM invoices
            GROUP BY project
            ORDER BY project
        """)
        results = cur.fetchall()
        conn.close()

        self.projects_table.setRowCount(0)
        for row_index, row in enumerate(results):
            project, count, revenue = row
            self.projects_table.insertRow(row_index)
            self.projects_table.setItem(row_index, 0, QTableWidgetItem(project or "N/A"))
            self.projects_table.setItem(row_index, 1, QTableWidgetItem(str(count)))
            self.projects_table.setItem(row_index, 2, QTableWidgetItem(f"₹{revenue:,.0f}" if revenue else "₹0"))