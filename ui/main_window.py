from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout,
    QPushButton, QVBoxLayout
)

from ui.company_screen import CompanyScreen
from ui.engineer_screen import EngineerScreen
from ui.invoice_screen import InvoiceScreen
from ui.reports_screen import ReportsScreen
from ui.projects_screen import ProjectsScreen


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Vendor Call & Invoice Management System")
        self.setMinimumSize(1000, 600)

        self.setStyleSheet("""
       QPushButton {
            background-color: #2E86C1;
            color: white;
            padding: 4px 10px;
            border-radius: 3px;
            font-size: 12px;
            min-height: 28px;
        }

        QPushButton:hover {
            background-color: #1B4F72;
        }

        QTableWidget {
            gridline-color: #dddddd;
            font-size: 12px;
        }

        QHeaderView::section {
            background-color: #EAECEE;
            padding: 6px;
            border: 1px solid #cccccc;
            font-weight: bold;
        }

        QGroupBox {
            font-weight: bold;
            border: 1px solid #cccccc;
            border-radius: 5px;
            padding: 8px;
        }

        QMessageBox QPushButton {
            min-width: 80px;
            min-height: 26px;
        }
        """)

        # Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)

        # Sidebar
        sidebar_layout = QVBoxLayout()

        btn_clients = QPushButton("Clients")
        btn_projects = QPushButton("Projects")
        btn_engineers = QPushButton("Engineers")
        btn_engineers.clicked.connect(self.show_engineers)
        btn_invoices = QPushButton("Invoices")
        btn_reports = QPushButton("Reports")

        btn_clients.clicked.connect(self.show_companies)
        btn_invoices.clicked.connect(self.show_invoices)
        btn_reports.clicked.connect(self.show_reports)
        btn_projects.clicked.connect(self.show_projects)

        for btn in [btn_clients, btn_projects, btn_engineers, btn_invoices, btn_reports]:
            btn.setFixedHeight(40)
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()

        # Content Area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout()
        self.content_widget.setLayout(self.content_layout)

        # Load Company Screen by default
        self.company_screen = CompanyScreen()
        self.content_layout.addWidget(self.company_screen)

        self.invoice_screen = InvoiceScreen()

        # Add to main layout
        main_layout.addLayout(sidebar_layout, 1)
        main_layout.addWidget(self.content_widget, 4)


    def show_companies(self):
        # Clear existing widgets
        for i in reversed(range(self.content_layout.count())):
            widget = self.content_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Load Company Screen
        self.content_layout.addWidget(self.company_screen)

    def show_engineers(self):
        layout = self.content_widget.layout()
        for i in reversed(range(layout.count())):
            layout.itemAt(i).widget().setParent(None)

        from ui.engineer_screen import EngineerScreen
        engineer_screen = EngineerScreen()
        layout.addWidget(engineer_screen)

    def show_invoices(self):
        layout = self.content_widget.layout()

        for i in reversed(range(layout.count())):
            layout.itemAt(i).widget().setParent(None)

        layout.addWidget(self.invoice_screen)
        self.invoice_screen.load_dropdowns()

    def show_reports(self):
        layout = self.content_widget.layout()

        for i in reversed(range(layout.count())):
            layout.itemAt(i).widget().setParent(None)

        reports_screen = ReportsScreen()
        layout.addWidget(reports_screen)

    def show_projects(self):
        layout = self.content_widget.layout()

        for i in reversed(range(layout.count())):
            layout.itemAt(i).widget().setParent(None)

        projects_screen = ProjectsScreen()
        layout.addWidget(projects_screen)
