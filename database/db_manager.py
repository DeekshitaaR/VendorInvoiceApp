import sqlite3
import os

class DatabaseManager:

    
    def __init__(self, db_name=None):
        if db_name is None:
            # DB folder relative to this file
            db_folder = os.path.join(os.path.dirname(__file__), "database","database")
            os.makedirs(db_folder, exist_ok=True)
            db_name = os.path.join(db_folder, "vendor_invoice.db")

        self.db_name = db_name

        # Only create tables if the DB is empty
        if not os.path.exists(self.db_name) or os.path.getsize(self.db_name) == 0:
            self.create_tables()

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        conn = self.connect()
        cursor = conn.cursor()

        # -------- Companies Table --------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            contact_person TEXT,
            email TEXT,
            contact_number TEXT,
            gst_number TEXT,
            pan_number TEXT,
            address TEXT
        )
        """)

        # -------- Engineers Table --------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS engineers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            engineer_name TEXT NOT NULL,
            contact_number TEXT
        )
        """)

        # -------- Invoices Table --------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            invoice_no TEXT PRIMARY KEY,
            company_name TEXT NOT NULL,
            project TEXT,
            engineer_name TEXT NOT NULL,
            visit_start TEXT NOT NULL,
            visit_end TEXT NOT NULL,
            days INTEGER NOT NULL,
            per_day_cost REAL NOT NULL,
            gst_percent REAL NOT NULL,
            total_amount REAL NOT NULL,
            ticket_no TEXT,
            billing_status TEXT DEFAULT 'Pending',
            payment_status TEXT DEFAULT 'Pending',
            created_at TEXT NOT NULL
        )
        """)

        conn.commit()
        conn.close()
