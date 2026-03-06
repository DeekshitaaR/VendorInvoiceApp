from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout, QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView
)
from PySide6.QtCore import Qt
from database.db_manager import DatabaseManager

class ReportsScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.db = DatabaseManager()

        layout = QVBoxLayout()

        # Revenue Dashboard Section
        revenue_group = QGroupBox("Revenue Dashboard")
        revenue_group.setStyleSheet("""
        QGroupBox {
            font-weight: bold;
            border: 2px solid #2E86C1;
            border-radius: 10px;
            padding: 10px;
            margin: 10px;
            background-color: #F8F9FA;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
            color: #2E86C1;
            font-weight: bold;
            font-size: 18px;
        }
        """)
        revenue_layout = QVBoxLayout()

        # Dashboard cards
        cards_layout = QVBoxLayout()

        # Row 1
        row1 = QHBoxLayout()
        self.total_invoices_card = self.create_card("Total Invoices", "0", "#9C27B0", "#2196F3")  # Purple border, Blue value
        self.total_revenue_card = self.create_card("Total Revenue", "₹0", "#9C27B0", "#4CAF50")  # Purple border, Green value
        row1.addWidget(self.total_invoices_card)
        row1.addWidget(self.total_revenue_card)
        cards_layout.addLayout(row1)

        # Row 2
        row2 = QHBoxLayout()
        self.total_gst_card = self.create_card("Total GST", "₹0", "#9C27B0", "#FF9800")  # Purple border, Orange value
        self.projects_completed_card = self.create_card("Projects Completed", "0", "#9C27B0", "#9C27B0")  # Purple border, Purple value
        row2.addWidget(self.total_gst_card)
        row2.addWidget(self.projects_completed_card)
        cards_layout.addLayout(row2)

        revenue_layout.addLayout(cards_layout)
        revenue_group.setLayout(revenue_layout)
        layout.addWidget(revenue_group)

        # Engineer Performance Section
        perf_group = QGroupBox("Engineer Analytics")
        perf_group.setStyleSheet("""
        QGroupBox {
            font-weight: bold;
            border: 2px solid #2E86C1;
            border-radius: 10px;
            padding: 10px;
            margin: 10px;
            background-color: #F8F9FA;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
            color: #2E86C1;
            font-weight: bold;
            font-size: 16px;
        }
        """)
        perf_layout = QVBoxLayout()
        self.perf_table = QTableWidget()
        self.perf_table.setColumnCount(5)
        self.perf_table.setHorizontalHeaderLabels(["Engineer", "Projects", "Total Days", "Revenue", "Avg Duration"])
        self.perf_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.perf_table.verticalHeader().setVisible(False)
        self.perf_table.setEditTriggers(QTableWidget.NoEditTriggers)
        perf_layout.addWidget(self.perf_table)
        perf_group.setLayout(perf_layout)
        layout.addWidget(perf_group)

        # Payment Status Section
        payment_group = QGroupBox("Payment Status")
        payment_group.setStyleSheet("""
        QGroupBox {
            font-weight: bold;
            border: 2px solid #2E86C1;
            border-radius: 10px;
            padding: 10px;
            margin: 10px;
            background-color: #F8F9FA;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
            color: #2E86C1;
            font-weight: bold;
            font-size: 18px;
        }
        """)
        payment_layout = QVBoxLayout()
        payment_cards_layout = QHBoxLayout()
        self.paid_invoices_card = self.create_card("Paid Invoices", "0", "#4CAF50")
        self.pending_invoices_card = self.create_card("Pending Invoices", "0", "#FF5722")
        payment_cards_layout.addWidget(self.paid_invoices_card)
        payment_cards_layout.addWidget(self.pending_invoices_card)
        payment_layout.addLayout(payment_cards_layout)
        payment_group.setLayout(payment_layout)
        layout.addWidget(payment_group)

        layout.addStretch()

        self.setLayout(layout)

        self.update_dashboard()

    def create_card(self, title, value, border_color="#9C27B0", value_color=None):
        if value_color is None:
            value_color = border_color
        
        group = QGroupBox()
        group.setStyleSheet(f"""
        QGroupBox {{
            border: 2px solid {border_color};
            border-radius: 10px;
            padding: 10px;
            margin: 5px;
            background-color: #F8F9FA;
        }}
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
            color: {border_color};
            font-weight: bold;
            font-size: 14px;
        }}
        """)
        group.setTitle(title)

        card_layout = QVBoxLayout()
        value_label = QLabel(value)
        value_label.setStyleSheet(f"font-size: 28px; font-weight: bold; color: {value_color}; text-align: center;")
        value_label.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(value_label)
        group.value_label = value_label  # Store reference
        group.setLayout(card_layout)
        return group

    def update_dashboard(self):
        conn = self.db.connect()
        cur = conn.cursor()

        # Total Invoices
        cur.execute("SELECT COUNT(*) FROM invoices")
        total_invoices = cur.fetchone()[0]

        # Total Revenue
        cur.execute("SELECT SUM(total_amount) FROM invoices")
        total_revenue = cur.fetchone()[0] or 0

        # Total GST
        cur.execute("""
            SELECT SUM(total_amount - (total_amount / (1 + gst_percent / 100.0)))
            FROM invoices
        """)
        total_gst = cur.fetchone()[0] or 0

        # Projects Completed
        cur.execute("SELECT COUNT(DISTINCT project) FROM invoices WHERE billing_status = 'Completed'")
        projects_completed = cur.fetchone()[0]

        conn.close()

        # Format and update labels
        self.total_invoices_card.value_label.setText(str(total_invoices))
        self.total_revenue_card.value_label.setText(f"₹{total_revenue:,.0f}")
        self.total_gst_card.value_label.setText(f"₹{total_gst:,.0f}")
        self.projects_completed_card.value_label.setText(str(projects_completed))

        self.update_performance()
        self.update_payment_status()

    def update_payment_status(self):
        conn = self.db.connect()
        cur = conn.cursor()

        # Count paid invoices
        cur.execute("SELECT COUNT(*) FROM invoices WHERE payment_status = 'Paid'")
        paid_count = cur.fetchone()[0]

        # Count pending invoices
        cur.execute("SELECT COUNT(*) FROM invoices WHERE payment_status = 'Pending'")
        pending_count = cur.fetchone()[0]

        conn.close()

        self.paid_invoices_card.value_label.setText(str(paid_count))
        self.pending_invoices_card.value_label.setText(str(pending_count))

    def update_performance(self):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            SELECT engineer_name, COUNT(DISTINCT project) as projects, 
                   SUM(days) as total_days, SUM(total_amount) as revenue
            FROM invoices 
            GROUP BY engineer_name
        """)
        results = cur.fetchall()
        conn.close()

        self.perf_table.setRowCount(0)
        for row_index, row in enumerate(results):
            engineer, projects, total_days, revenue = row
            avg_duration = total_days / projects if projects > 0 else 0
            self.perf_table.insertRow(row_index)
            self.perf_table.setItem(row_index, 0, QTableWidgetItem(engineer))
            self.perf_table.setItem(row_index, 1, QTableWidgetItem(str(projects)))
            self.perf_table.setItem(row_index, 2, QTableWidgetItem(str(total_days)))
            self.perf_table.setItem(row_index, 3, QTableWidgetItem(f"₹{revenue:,.0f}"))
            self.perf_table.setItem(row_index, 4, QTableWidgetItem(f"{avg_duration:.1f} days"))