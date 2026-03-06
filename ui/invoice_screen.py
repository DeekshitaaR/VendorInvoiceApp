# # from PySide6.QtWidgets import (
# #     QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFormLayout,
# #     QComboBox, QLineEdit, QPushButton, QListWidget,
# #     QTableWidget, QTableWidgetItem, QGroupBox,
# #     QAbstractItemView, QHeaderView, QMessageBox, QDateEdit
# # )
# # from PySide6.QtCore import Qt, QDate
# # from database.db_manager import DatabaseManager

# # from reportlab.platypus import SimpleDocTemplate, Paragraph, Table
# # from reportlab.lib.styles import getSampleStyleSheet


# # class InvoiceScreen(QWidget):

# #     def __init__(self):
# #         super().__init__()

# #         self.db = DatabaseManager()
# #         self.selected_invoice_no = None
# #         self.current_billing_status = None

# #         main_layout = QVBoxLayout()

# #         title = QLabel("Invoice Management")
# #         title.setStyleSheet("font-size:18px;font-weight:bold")
# #         main_layout.addWidget(title)

# #         # ---------- TOP BUTTONS ----------
# #         top_btns = QHBoxLayout()

# #         self.create_btn = QPushButton("Create")
# #         self.update_btn = QPushButton("Update")

# #         top_btns.addWidget(self.create_btn)
# #         top_btns.addWidget(self.update_btn)

# #         main_layout.addLayout(top_btns)

# #         self.create_btn.clicked.connect(self.enable_create_mode)
# #         self.update_btn.clicked.connect(self.enable_update_mode)

# #         # ---------- FORM ----------
# #         self.form_group = QGroupBox("Invoice Details")
# #         self.form_group.setVisible(False)

# #         form_layout = QFormLayout()

# #         self.company_combo = QComboBox()
# #         self.company_combo.setFocusPolicy(Qt.StrongFocus)

# #         self.client_input = QLineEdit()
# #         self.ticket_input = QLineEdit()

# #         self.engineer_list = QListWidget()
# #         self.engineer_list.setSelectionMode(QAbstractItemView.MultiSelection)
# #         self.engineer_list.setFocusPolicy(Qt.StrongFocus)

# #         self.from_date = QDateEdit(calendarPopup=True)
# #         self.to_date = QDateEdit(calendarPopup=True)

# #         self.cost_input = QLineEdit()

# #         self.gst_combo = QComboBox()
# #         self.gst_combo.addItems(["Yes", "No"])

# #         self.total_label = QLabel("0")

# #         self.action_btn = QPushButton("Create Invoice")
# #         self.action_btn.clicked.connect(self.process_invoice)

# #         form_layout.addRow("Company:", self.company_combo)
# #         form_layout.addRow("Client:", self.client_input)
# #         form_layout.addRow("Ticket:", self.ticket_input)
# #         form_layout.addRow("Engineers:", self.engineer_list)
# #         form_layout.addRow("From Date:", self.from_date)
# #         form_layout.addRow("To Date:", self.to_date)
# #         form_layout.addRow("Per Day Cost:", self.cost_input)
# #         form_layout.addRow("GST:", self.gst_combo)
# #         form_layout.addRow("Total:", self.total_label)
# #         form_layout.addRow(self.action_btn)

# #         self.form_group.setLayout(form_layout)
# #         main_layout.addWidget(self.form_group)

# #         # ---------- TABLE ----------
# #         self.invoice_table = QTableWidget()
# #         self.invoice_table.setColumnCount(8)

# #         self.invoice_table.setHorizontalHeaderLabels([
# #             "Invoice No", "Company", "Client",
# #             "Engineers", "Days",
# #             "Total", "Billing", "Payment"
# #         ])

# #         self.invoice_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
# #         self.invoice_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
# #         self.invoice_table.setSelectionBehavior(QAbstractItemView.SelectRows)

# #         self.invoice_table.cellDoubleClicked.connect(self.update_payment_status)

# #         main_layout.addWidget(self.invoice_table)

# #         self.setLayout(main_layout)

# #         # ---------- LOAD ----------
# #         self.load_companies()
# #         self.load_engineers()
# #         self.load_invoices()

# #     # ---------------- LOAD DATA ----------------

# #     def load_companies(self):
# #         conn = self.db.connect()
# #         cur = conn.cursor()
# #         cur.execute("SELECT company_name FROM companies")
# #         self.company_combo.clear()

# #         for row in cur.fetchall():
# #             self.company_combo.addItem(row[0])

# #         conn.close()

# #     def load_engineers(self):
# #         conn = self.db.connect()
# #         cur = conn.cursor()
# #         cur.execute("SELECT engineer_name FROM engineers")

# #         self.engineer_list.clear()

# #         for row in cur.fetchall():
# #             self.engineer_list.addItem(row[0])

# #         conn.close()

# #     # ---------------- MODES ----------------

# #     def enable_create_mode(self):
# #         self.clear_form()
# #         self.selected_invoice_no = None
# #         self.action_btn.setText("Create Invoice")
# #         self.ticket_input.setEnabled(True)
# #         self.form_group.setVisible(True)

# #     def enable_update_mode(self):

# #         row = self.invoice_table.currentRow()

# #         if row < 0:
# #             QMessageBox.warning(self, "Select Invoice", "Select invoice first")
# #             return

# #         self.selected_invoice_no = self.invoice_table.item(row, 0).text()
# #         self.current_billing_status = self.invoice_table.item(row, 6).text()

# #         self.populate_form(row)

# #         if self.current_billing_status == "Pending":
# #             self.action_btn.setText("Generate Invoice")
# #             self.ticket_input.setEnabled(True)
# #         else:
# #             self.action_btn.setText("Update Invoice")
# #             self.ticket_input.setEnabled(False)

# #         self.form_group.setVisible(True)

# #     # ---------------- FORM POPULATE ----------------

# #     def populate_form(self, row):

# #         invoice_no = self.invoice_table.item(row, 0).text()

# #         conn = self.db.connect()
# #         cur = conn.cursor()

# #         cur.execute("""
# #         SELECT company_name, client_name, engineer_names,
# #             visit_dates, per_day_cost, gst_bill
# #         FROM invoices WHERE invoice_no=?
# #         """, (invoice_no,))

# #         data = cur.fetchone()
# #         conn.close()

# #         # Set company + client
# #         self.company_combo.setCurrentText(data[0])
# #         self.client_input.setText(data[1])

# #         # Engineers
# #         engineers = data[2].split(", ")
# #         for i in range(self.engineer_list.count()):
# #             item = self.engineer_list.item(i)
# #             item.setSelected(item.text() in engineers)

# #         # Dates
# #         d1, d2 = data[3].split(" to ")
# #         self.from_date.setDate(QDate.fromString(d1, "yyyy-MM-dd"))
# #         self.to_date.setDate(QDate.fromString(d2, "yyyy-MM-dd"))

# #         # Per day cost
# #         self.cost_input.setText(str(data[4]))

# #         # GST restore
# #         self.gst_combo.setCurrentText(data[5])


# #     # ---------------- PROCESS ----------------

# #     def process_invoice(self):

# #         company = self.company_combo.currentText()
# #         client = self.client_input.text()
# #         ticket = self.ticket_input.text()

# #         engineers = [i.text() for i in self.engineer_list.selectedItems()]
# #         engineer_str = ", ".join(engineers)

# #         from_date = self.from_date.date().toString("yyyy-MM-dd")
# #         to_date = self.to_date.date().toString("yyyy-MM-dd")

# #         days = self.from_date.date().daysTo(self.to_date.date()) + 1
# #         cost = float(self.cost_input.text())

# #         gst = self.gst_combo.currentText()

# #         total = round(days * cost, 2)
# #         if gst == "Yes":
# #             total = round(total + (total * 0.18), 2)

# #         self.total_label.setText(str(total))

# #         today = QDate.currentDate().toString("yyyy-MM-dd")

# #         conn = self.db.connect()
# #         cur = conn.cursor()

# #         # ---------------- CREATE MODE ----------------
# #         if not self.selected_invoice_no:

# #             cur.execute("SELECT COUNT(*) FROM invoices")
# #             count = cur.fetchone()[0] + 1

# #             invoice_no = f"INV-2026-{str(count).zfill(4)}"

# #             cur.execute("""
# #             INSERT INTO invoices
# #             (invoice_no, company_name, client_name, ticket_number,
# #             engineer_names, visit_dates, per_day_cost, total_amount,
# #             gst_bill, billing_status, payment_status, created_at)
# #             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
# #             """, (
# #                 invoice_no, company, client, "",
# #                 engineer_str, f"{from_date} to {to_date}",
# #                 cost, total, gst,
# #                 "Pending", "Pending", today
# #             ))

# #             QMessageBox.information(self, "Invoice Created",
# #                                     f"Draft Invoice {invoice_no} created")

# #         # ---------------- UPDATE MODE ----------------
# #         else:

# #             # Check billing status
# #             cur.execute("""
# #             SELECT billing_status FROM invoices
# #             WHERE invoice_no=?
# #             """, (self.selected_invoice_no,))

# #             billing_status = cur.fetchone()[0]

# #             # -------- GENERATE INVOICE --------
# #             if billing_status == "Pending":

# #                 if ticket.strip() == "":
# #                     QMessageBox.warning(self, "Missing Ticket",
# #                                         "Enter Ticket Number before generating invoice")
# #                     conn.close()
# #                     return

# #                 cur.execute("""
# #                 UPDATE invoices SET
# #                 ticket_number=?,
# #                 engineer_names=?,
# #                 visit_dates=?,
# #                 per_day_cost=?,
# #                 total_amount=?,
# #                 gst_bill=?,
# #                 billing_status='Completed'
# #                 WHERE invoice_no=?
# #                 """, (
# #                     ticket, engineer_str,
# #                     f"{from_date} to {to_date}",
# #                     cost, total, gst,
# #                     self.selected_invoice_no
# #                 ))

# #                 # Generate PDF
# #                 self.generate_pdf(self.selected_invoice_no)

# #                 QMessageBox.information(self, "Invoice Generated",
# #                                         f"Invoice {self.selected_invoice_no} generated and downloaded")

# #             # -------- NORMAL UPDATE --------
# #             else:

# #                 cur.execute("""
# #                 UPDATE invoices SET
# #                 company_name=?,
# #                 client_name=?,
# #                 engineer_names=?,
# #                 visit_dates=?,
# #                 per_day_cost=?,
# #                 total_amount=?,
# #                 gst_bill=?
# #                 WHERE invoice_no=?
# #                 """, (
# #                     company, client, engineer_str,
# #                     f"{from_date} to {to_date}",
# #                     cost, total, gst,
# #                     self.selected_invoice_no
# #                 ))

# #                 QMessageBox.information(self, "Updated",
# #                                         "Invoice details updated successfully")

# #         conn.commit()
# #         conn.close()

# #         self.form_group.setVisible(False)
# #         self.clear_form()
# #         self.load_invoices()


# #     # ---------------- LOAD TABLE ----------------

# #     def load_invoices(self):

# #         conn = self.db.connect()
# #         cur = conn.cursor()

# #         cur.execute("""
# #         SELECT invoice_no, company_name, client_name,
# #                engineer_names, visit_dates,
# #                total_amount, billing_status, payment_status
# #         FROM invoices
# #         """)

# #         rows = cur.fetchall()

# #         self.invoice_table.setRowCount(0)

# #         for r, row in enumerate(rows):

# #             self.invoice_table.insertRow(r)

# #             d1, d2 = row[4].split(" to ")

# #             q1 = QDate.fromString(d1, "yyyy-MM-dd")
# #             q2 = QDate.fromString(d2, "yyyy-MM-dd")

# #             days = q1.daysTo(q2) + 1

# #             display = [
# #                 row[0], row[1], row[2],
# #                 row[3], days,
# #                 row[5], row[6], row[7]
# #             ]

# #             for c, value in enumerate(display):
# #                 self.invoice_table.setItem(r, c, QTableWidgetItem(str(value)))

# #         conn.close()

# #     # ---------------- PAYMENT UPDATE ----------------

# #     def update_payment_status(self, row, col):

# #         if col != 7:
# #             return

# #         invoice_no = self.invoice_table.item(row, 0).text()
# #         current = self.invoice_table.item(row, col).text()

# #         new = "Paid" if current == "Pending" else "Pending"

# #         conn = self.db.connect()
# #         cur = conn.cursor()

# #         cur.execute("""
# #         UPDATE invoices SET payment_status=?
# #         WHERE invoice_no=?
# #         """, (new, invoice_no))

# #         conn.commit()
# #         conn.close()

# #         self.invoice_table.item(row, col).setText(new)

# #     # ---------------- PDF GENERATION ----------------

# #     def generate_pdf(self, invoice_no):

# #         conn = self.db.connect()
# #         cur = conn.cursor()

# #         cur.execute("""
# #         SELECT invoice_no, company_name, client_name,
# #                engineer_names, visit_dates,
# #                total_amount
# #         FROM invoices WHERE invoice_no=?
# #         """, (invoice_no,))

# #         data = cur.fetchone()
# #         conn.close()

# #         file_name = f"invoices/{invoice_no}.pdf"

# #         pdf = SimpleDocTemplate(file_name)
# #         styles = getSampleStyleSheet()

# #         content = []

# #         title = Paragraph(f"<b>INVOICE : {invoice_no}</b>", styles["Title"])
# #         content.append(title)

# #         table_data = [
# #             ["Company", data[1]],
# #             ["Client", data[2]],
# #             ["Engineers", data[3]],
# #             ["Visit Dates", data[4]],
# #             ["Total Amount", f"₹ {data[5]}"]
# #         ]

# #         table = Table(table_data)
# #         content.append(table)

# #         pdf.build(content)
# #         import os
# #         os.startfile(file_name)

# #     # ---------------- CLEAR ----------------

# #     def clear_form(self):

# #         self.client_input.clear()
# #         self.ticket_input.clear()
# #         self.cost_input.clear()

# #         self.total_label.setText("0")

# #         for i in range(self.engineer_list.count()):
# #             self.engineer_list.item(i).setSelected(False)

# #         self.from_date.setDate(QDate.currentDate())
# #         self.to_date.setDate(QDate.currentDate())

# #         self.gst_combo.setCurrentIndex(0)

# from PySide6.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFormLayout,
#     QComboBox, QLineEdit, QPushButton, QListWidget,
#     QTableWidget, QTableWidgetItem, QGroupBox,
#     QAbstractItemView, QHeaderView, QMessageBox, QDateEdit
# )
# from PySide6.QtCore import Qt, QDate
# from database.db_manager import DatabaseManager

# from reportlab.platypus import SimpleDocTemplate, Paragraph, Table
# from reportlab.lib.styles import getSampleStyleSheet

# import os


# class InvoiceScreen(QWidget):

#     def __init__(self):
#         super().__init__()

#         self.db = DatabaseManager()
#         self.selected_invoice_no = None
#         self.current_billing_status = None

#         main_layout = QVBoxLayout()

#         title = QLabel("Invoice Management")
#         title.setStyleSheet("font-size:18px;font-weight:bold")
#         main_layout.addWidget(title)

#         # ---------- TOP BUTTONS ----------
#         btn_layout = QHBoxLayout()

#         self.create_btn = QPushButton("Create")
#         self.update_btn = QPushButton("Update")

#         btn_layout.addWidget(self.create_btn)
#         btn_layout.addWidget(self.update_btn)

#         main_layout.addLayout(btn_layout)

#         self.create_btn.clicked.connect(self.enable_create_mode)
#         self.update_btn.clicked.connect(self.enable_update_mode)

#         # ---------- FORM ----------
#         self.form_group = QGroupBox("Invoice Details")
#         self.form_group.setVisible(False)

#         form_layout = QFormLayout()

#         self.company_combo = QComboBox()
#         self.client_input = QLineEdit()
#         self.ticket_input = QLineEdit()

#         self.engineer_list = QListWidget()
#         self.engineer_list.setSelectionMode(QAbstractItemView.MultiSelection)

#         self.from_date = QDateEdit(calendarPopup=True)
#         self.to_date = QDateEdit(calendarPopup=True)

#         self.cost_input = QLineEdit()

#         self.gst_combo = QComboBox()
#         self.gst_combo.addItems(["Yes", "No"])

#         self.total_label = QLabel("0")

#         self.action_btn = QPushButton("Create Invoice")
#         self.action_btn.clicked.connect(self.process_invoice)

#         form_layout.addRow("Company:", self.company_combo)
#         form_layout.addRow("Client:", self.client_input)
#         form_layout.addRow("Ticket:", self.ticket_input)
#         form_layout.addRow("Engineers:", self.engineer_list)
#         form_layout.addRow("From Date:", self.from_date)
#         form_layout.addRow("To Date:", self.to_date)
#         form_layout.addRow("Per Day Cost:", self.cost_input)
#         form_layout.addRow("GST:", self.gst_combo)
#         form_layout.addRow("Total:", self.total_label)
#         form_layout.addRow(self.action_btn)

#         self.form_group.setLayout(form_layout)
#         main_layout.addWidget(self.form_group)

#         # ---------- TABLE ----------
#         self.invoice_table = QTableWidget()
#         self.invoice_table.setColumnCount(8)

#         self.invoice_table.setHorizontalHeaderLabels([
#             "Invoice No", "Company", "Client",
#             "Engineers", "Days",
#             "Total", "Billing", "Payment"
#         ])

#         self.invoice_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
#         self.invoice_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
#         self.invoice_table.setSelectionBehavior(QAbstractItemView.SelectRows)

#         self.invoice_table.cellDoubleClicked.connect(self.update_payment_status)

#         main_layout.addWidget(self.invoice_table)

#         self.setLayout(main_layout)

#         # ---------- LOAD ----------
#         self.load_companies()
#         self.load_engineers()
#         self.load_invoices()

#     # ---------------- LOAD DATA ----------------

#     def load_companies(self):
#         conn = self.db.connect()
#         cur = conn.cursor()

#         cur.execute("SELECT company_name FROM companies")
#         self.company_combo.clear()

#         for row in cur.fetchall():
#             self.company_combo.addItem(row[0])

#         conn.close()

#     def load_engineers(self):
#         conn = self.db.connect()
#         cur = conn.cursor()

#         cur.execute("SELECT engineer_name FROM engineers")
#         self.engineer_list.clear()

#         for row in cur.fetchall():
#             self.engineer_list.addItem(row[0])

#         conn.close()

#     # ---------------- MODES ----------------

#     def enable_create_mode(self):
#         self.clear_form()
#         self.selected_invoice_no = None
#         self.action_btn.setText("Create Invoice")
#         self.ticket_input.setEnabled(False)
#         self.form_group.setVisible(True)

#     def enable_update_mode(self):

#         row = self.invoice_table.currentRow()

#         if row < 0:
#             QMessageBox.warning(self, "Select Invoice", "Select invoice first")
#             return

#         self.selected_invoice_no = self.invoice_table.item(row, 0).text()
#         self.current_billing_status = self.invoice_table.item(row, 6).text()

#         self.populate_form()

#         if self.current_billing_status == "Pending":
#             self.action_btn.setText("Generate Invoice")
#             self.ticket_input.setEnabled(True)
#         else:
#             self.action_btn.setText("Update Invoice")
#             self.ticket_input.setEnabled(False)

#         self.form_group.setVisible(True)

#     # ---------------- FORM POPULATE ----------------

#     def populate_form(self):

#         conn = self.db.connect()
#         cur = conn.cursor()

#         cur.execute("""
#         SELECT company_name, client_name, engineer_names,
#                visit_dates, per_day_cost, gst_bill
#         FROM invoices WHERE invoice_no=?
#         """, (self.selected_invoice_no,))

#         data = cur.fetchone()
#         conn.close()

#         self.company_combo.setCurrentText(data[0])
#         self.client_input.setText(data[1])

#         engineers = data[2].split(", ")
#         for i in range(self.engineer_list.count()):
#             item = self.engineer_list.item(i)
#             item.setSelected(item.text() in engineers)

#         d1, d2 = data[3].split(" to ")
#         self.from_date.setDate(QDate.fromString(d1, "yyyy-MM-dd"))
#         self.to_date.setDate(QDate.fromString(d2, "yyyy-MM-dd"))

#         self.cost_input.setText(str(data[4]))
#         self.gst_combo.setCurrentText(data[5])

#     # ---------------- PROCESS ----------------

#     def process_invoice(self):

#         company = self.company_combo.currentText()
#         client = self.client_input.text()

#         engineers = [i.text() for i in self.engineer_list.selectedItems()]
#         engineer_str = ", ".join(engineers)

#         from_date = self.from_date.date().toString("yyyy-MM-dd")
#         to_date = self.to_date.date().toString("yyyy-MM-dd")

#         days = self.from_date.date().daysTo(self.to_date.date()) + 1
#         cost = float(self.cost_input.text())

#         gst = self.gst_combo.currentText()

#         total = round(days * cost, 2)
#         if gst == "Yes":
#             total = round(total * 1.18, 2)

#         self.total_label.setText(str(total))

#         today = QDate.currentDate().toString("yyyy-MM-dd")

#         conn = self.db.connect()
#         cur = conn.cursor()

#         # ---------- CREATE ----------
#         if not self.selected_invoice_no:

#             cur.execute("SELECT COUNT(*) FROM invoices")
#             count = cur.fetchone()[0] + 1

#             invoice_no = f"INV-2026-{str(count).zfill(4)}"

#             cur.execute("""
#             INSERT INTO invoices
#             (invoice_no, company_name, client_name, ticket_number,
#              engineer_names, visit_dates, per_day_cost,
#              total_amount, gst_bill,
#              billing_status, payment_status, created_at)
#             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
#             """, (
#                 invoice_no, company, client, "",
#                 engineer_str, f"{from_date} to {to_date}",
#                 cost, total, gst,
#                 "Pending", "Pending", today
#             ))

#             QMessageBox.information(self, "Draft Created",
#                                     f"Invoice {invoice_no} created")

#         # ---------- UPDATE ----------
#         else:

#             cur.execute("SELECT billing_status FROM invoices WHERE invoice_no=?",
#                         (self.selected_invoice_no,))
#             billing_status = cur.fetchone()[0]

#             # GENERATE
#             if billing_status == "Pending":

#                 ticket = self.ticket_input.text().strip()

#                 if ticket == "":
#                     QMessageBox.warning(self, "Ticket Missing",
#                                         "Enter ticket number")
#                     conn.close()
#                     return

#                 cur.execute("""
#                 UPDATE invoices SET
#                 ticket_number=?,
#                 engineer_names=?,
#                 visit_dates=?,
#                 per_day_cost=?,
#                 total_amount=?,
#                 gst_bill=?,
#                 billing_status='Completed'
#                 WHERE invoice_no=?
#                 """, (
#                     ticket, engineer_str,
#                     f"{from_date} to {to_date}",
#                     cost, total, gst,
#                     self.selected_invoice_no
#                 ))

#                 conn.commit()
#                 conn.close()

#                 self.generate_pdf(self.selected_invoice_no)

#                 QMessageBox.information(self, "Invoice Generated",
#                                         "PDF generated and downloaded")

#             # NORMAL UPDATE
#             else:

#                 cur.execute("""
#                 UPDATE invoices SET
#                 company_name=?,
#                 client_name=?,
#                 engineer_names=?,
#                 visit_dates=?,
#                 per_day_cost=?,
#                 total_amount=?,
#                 gst_bill=?
#                 WHERE invoice_no=?
#                 """, (
#                     company, client, engineer_str,
#                     f"{from_date} to {to_date}",
#                     cost, total, gst,
#                     self.selected_invoice_no
#                 ))

#                 QMessageBox.information(self, "Updated",
#                                         "Invoice updated")

#         conn.commit()
#         conn.close()

#         self.form_group.setVisible(False)
#         self.clear_form()
#         self.load_invoices()

#     # ---------------- LOAD TABLE ----------------

#     def load_invoices(self):

#         conn = self.db.connect()
#         cur = conn.cursor()

#         cur.execute("""
#         SELECT invoice_no, company_name, client_name,
#                engineer_names, visit_dates,
#                total_amount, billing_status, payment_status
#         FROM invoices
#         """)

#         rows = cur.fetchall()
#         self.invoice_table.setRowCount(0)

#         for r, row in enumerate(rows):

#             self.invoice_table.insertRow(r)

#             d1, d2 = row[4].split(" to ")
#             days = QDate.fromString(d1, "yyyy-MM-dd").daysTo(
#                    QDate.fromString(d2, "yyyy-MM-dd")) + 1

#             display = [
#                 row[0], row[1], row[2],
#                 row[3], days,
#                 row[5], row[6], row[7]
#             ]

#             for c, value in enumerate(display):
#                 self.invoice_table.setItem(r, c, QTableWidgetItem(str(value)))

#         conn.close()

#     # ---------------- PAYMENT UPDATE ----------------

#     def update_payment_status(self, row, col):

#         if col != 7:
#             return

#         invoice_no = self.invoice_table.item(row, 0).text()
#         current = self.invoice_table.item(row, col).text()

#         new = "Paid" if current == "Pending" else "Pending"

#         conn = self.db.connect()
#         cur = conn.cursor()

#         cur.execute("UPDATE invoices SET payment_status=? WHERE invoice_no=?",
#                     (new, invoice_no))

#         conn.commit()
#         conn.close()

#         self.invoice_table.item(row, col).setText(new)

#     # ---------------- PDF ----------------

#     def generate_pdf(self, invoice_no):

#         os.makedirs("invoices", exist_ok=True)

#         conn = self.db.connect()
#         cur = conn.cursor()

#         cur.execute("""
#         SELECT invoice_no, company_name, client_name,
#                engineer_names, visit_dates, total_amount
#         FROM invoices WHERE invoice_no=?
#         """, (invoice_no,))

#         data = cur.fetchone()
#         conn.close()

#         file_name = f"invoices/{invoice_no}.pdf"

#         pdf = SimpleDocTemplate(file_name)
#         styles = getSampleStyleSheet()

#         content = []

#         title = Paragraph(f"<b>INVOICE : {invoice_no}</b>", styles["Title"])
#         content.append(title)

#         table_data = [
#             ["Company", data[1]],
#             ["Client", data[2]],
#             ["Engineers", data[3]],
#             ["Visit Dates", data[4]],
#             ["Total Amount", f"₹ {data[5]}"]
#         ]

#         content.append(Table(table_data))
#         pdf.build(content)

#         os.startfile(file_name)

#     # ---------------- CLEAR ----------------

#     def clear_form(self):

#         self.client_input.clear()
#         self.ticket_input.clear()
#         self.cost_input.clear()

#         self.total_label.setText("0")

#         for i in range(self.engineer_list.count()):
#             self.engineer_list.item(i).setSelected(False)

#         self.from_date.setDate(QDate.currentDate())
#         self.to_date.setDate(QDate.currentDate())

#         self.gst_combo.setCurrentIndex(0)


import sys
import os
import sqlite3
from datetime import datetime

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTableWidget, QTableWidgetItem,
    QLabel, QLineEdit, QMessageBox,
    QComboBox, QDateEdit, QFormLayout, QFrame, QInputDialog
)

from PySide6.QtCore import Qt, QDate
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from database.db_manager import DatabaseManager
import yagmail
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

def send_email_smtp(gmail, password, to_email, subject, body, attachments=None):
    msg = MIMEMultipart()
    msg['From'] = gmail
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    if attachments:
        for attachment in attachments if isinstance(attachments, list) else [attachments]:
            with open(attachment, 'rb') as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(attachment)}')
                msg.attach(part)
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(gmail, password)
    text = msg.as_string()
    server.sendmail(gmail, to_email, text)
    server.quit()

class InvoiceScreen(QWidget):

    def __init__(self):
        super().__init__()

        self.selected_invoice_no = None
        self.current_billing_status = None
        self.db = DatabaseManager()

        self.setWindowTitle("Invoice Management")

        main_layout = QVBoxLayout()

        # ---------- ACTION BAR ----------
        action_layout = QHBoxLayout()

        self.add_btn = QPushButton("➕ Add Invoice")
        self.update_btn = QPushButton("✏ Update Invoice")

        action_layout.addWidget(self.add_btn)
        action_layout.addWidget(self.update_btn)
        action_layout.addStretch()

        main_layout.addLayout(action_layout)

        # ---------- TABLE ----------
        self.table = QTableWidget()
        self.table.setColumnCount(12)

        self.table.setHorizontalHeaderLabels([
            "Invoice No", "Company", "Engineer",
            "Start Date", "End Date", "Days",
            "Per Day Cost", "GST %", "Total", "Ticket",
            "Billing", "Payment"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        main_layout.addWidget(self.table)

        # ---------- FORM ----------
        self.form_widget = QFrame()
        self.form_widget.setFrameShape(QFrame.Box)
        self.form_widget.hide()

        form_layout = QFormLayout()

        self.company_cb = QComboBox()
        self.project_le = QLineEdit()
        self.engineer_cb = QComboBox()

        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)

        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)

        self.days_le = QLineEdit()
        self.days_le.setReadOnly(True)

        self.per_day_le = QLineEdit()

        self.gst_cb = QComboBox()
        self.gst_cb.addItems(["0", "5", "12", "18"])

        self.ticket_le = QLineEdit()

        self.submit_btn = QPushButton("Submit")
        self.cancel_btn = QPushButton("Cancel")

        form_layout.addRow("Company:", self.company_cb)
        form_layout.addRow("Project:", self.project_le)
        form_layout.addRow("Engineer:", self.engineer_cb)
        form_layout.addRow("Visit Start:", self.start_date)
        form_layout.addRow("Visit End:", self.end_date)
        form_layout.addRow("No of Days:", self.days_le)
        form_layout.addRow("Per Day Cost:", self.per_day_le)
        form_layout.addRow("GST %:", self.gst_cb)
        form_layout.addRow("Ticket No:", self.ticket_le)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.submit_btn)
        btn_layout.addWidget(self.cancel_btn)

        form_layout.addRow(btn_layout)

        self.form_widget.setLayout(form_layout)
        main_layout.addWidget(self.form_widget)

        self.setLayout(main_layout)

        # ---------- SIGNALS ----------
        self.add_btn.clicked.connect(self.open_add_form)
        self.update_btn.clicked.connect(self.open_update_form)

        self.cancel_btn.clicked.connect(self.close_form)
        self.submit_btn.clicked.connect(self.process_invoice)

        self.start_date.dateChanged.connect(self.calculate_days)
        self.end_date.dateChanged.connect(self.calculate_days)

        self.table.cellDoubleClicked.connect(self.update_payment_status)

        # ---------- LOAD ----------
        self.load_dropdowns()
        self.load_invoices()

    # ---------------- DATABASE ----------------

    def get_conn(self):
        return self.db.connect()

    # ---------------- DROPDOWNS ----------------

    def load_dropdowns(self):

        conn = self.get_conn()
        cur = conn.cursor()

        self.company_cb.clear()
        self.engineer_cb.clear()

        cur.execute("SELECT company_name FROM companies")
        for row in cur.fetchall():
            self.company_cb.addItem(row[0])

        cur.execute("SELECT engineer_name FROM engineers")
        for row in cur.fetchall():
            self.engineer_cb.addItem(row[0])

        conn.close()

    # ---------------- TABLE ----------------

    def load_invoices(self):

        conn = self.get_conn()
        cur = conn.cursor()

        cur.execute("""
        SELECT invoice_no, company_name, engineer_name, visit_start, visit_end, 
               days, per_day_cost, gst_percent, total_amount, ticket_no, 
               billing_status, payment_status 
        FROM invoices ORDER BY invoice_no DESC
        """)
        rows = cur.fetchall()

        self.table.setRowCount(len(rows))

        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))

        self.table.resizeColumnsToContents()
        conn.close()

    # ---------------- FORM ----------------

    def open_add_form(self):

        self.selected_invoice_no = None
        self.current_billing_status = "Pending"

        self.form_widget.show()
        self.submit_btn.setText("Generate Invoice")
        self.ticket_le.setEnabled(True)

        self.clear_form()

    def open_update_form(self):

        selected = self.table.currentRow()

        if selected < 0:
            QMessageBox.warning(self, "Select", "Select invoice to update")
            return

        self.selected_invoice_no = self.table.item(selected, 0).text()
        self.current_billing_status = self.table.item(selected, 10).text()

        self.form_widget.show()

        conn = self.get_conn()
        cur = conn.cursor()

        cur.execute("SELECT * FROM invoices WHERE invoice_no=?", (self.selected_invoice_no,))
        data = cur.fetchone()

        conn.close()

        self.company_cb.setCurrentText(data[1])
        self.project_le.setText(data[2])
        self.engineer_cb.setCurrentText(data[3])

        self.start_date.setDate(QDate.fromString(data[4], "yyyy-MM-dd"))
        self.end_date.setDate(QDate.fromString(data[5], "yyyy-MM-dd"))

        self.days_le.setText(str(data[6]))
        self.per_day_le.setText(str(data[7]))
        self.gst_cb.setCurrentText(str(data[8]))
        self.ticket_le.setText(data[9])

        if self.current_billing_status == "Completed":
            self.submit_btn.setText("Update Details")
            self.ticket_le.setEnabled(False)
        else:
            self.submit_btn.setText("Generate Invoice")
            self.ticket_le.setEnabled(True)

    def close_form(self):
        self.form_widget.hide()

    def clear_form(self):

        self.ticket_le.clear()
        self.per_day_le.clear()
        self.days_le.clear()
        self.gst_cb.setCurrentIndex(0)

        today = QDate.currentDate()
        self.start_date.setDate(today)
        self.end_date.setDate(today)

    # ---------------- LOGIC ----------------

    def calculate_days(self):

        s = self.start_date.date()
        e = self.end_date.date()

        days = s.daysTo(e) + 1

        if days < 1:
            self.days_le.setText("0")
        else:
            self.days_le.setText(str(days))

    def process_invoice(self):

        company = self.company_cb.currentText()
        project = self.project_le.text().strip()
        engineer = self.engineer_cb.currentText()

        start = self.start_date.date().toString("yyyy-MM-dd")
        end = self.end_date.date().toString("yyyy-MM-dd")

        days = int(self.days_le.text() or 0)
        per_day = float(self.per_day_le.text() or 0)
        gst = float(self.gst_cb.currentText())

        ticket = self.ticket_le.text()

        subtotal = days * per_day
        total = subtotal + (subtotal * gst / 100)

        conn = self.get_conn()
        cur = conn.cursor()

        cur.execute("SELECT email FROM companies WHERE company_name=?", (company,))
        email_row = cur.fetchone()
        email = email_row[0] if email_row and email_row[0] else None

        # ---------- UPDATE MODE ----------
        if self.selected_invoice_no:

            if self.current_billing_status == "Completed":

                cur.execute("""
                UPDATE invoices SET
                company_name=?, engineer_name=?,
                visit_start=?, visit_end=?,
                days=?, per_day_cost=?, gst_percent=?, total_amount=?
                WHERE invoice_no=?
                """, (
                    company, engineer, start, end,
                    days, per_day, gst, total,
                    self.selected_invoice_no
                ))

                conn.commit()
                conn.close()

                QMessageBox.information(self, "Updated", "Invoice updated")
                self.form_widget.hide()
                self.load_invoices()
                return

            # ---------- GENERATE ----------
            if not ticket:
                QMessageBox.warning(self, "Missing", "Enter ticket number")
                return

            cur.execute("""
            UPDATE invoices SET
            company_name=?, project=?, engineer_name=?,
            visit_start=?, visit_end=?,
            days=?, per_day_cost=?, gst_percent=?,
            total_amount=?, ticket_no=?,
            billing_status='Completed'
            WHERE invoice_no=?
            """, (
                company, project, engineer, start, end,
                days, per_day, gst,
                total, ticket,
                self.selected_invoice_no
            ))

            conn.commit()

            file_path = self.generate_pdf(self.selected_invoice_no)

            conn.close()

            if email:
                gmail, ok = QInputDialog.getText(self, 'Gmail', 'Enter your Gmail address:')
                if ok and gmail:
                    if '@' not in gmail:
                        gmail += '@gmail.com'
                    password, ok2 = QInputDialog.getText(self, 'App Password', 'Enter your Gmail app password:', QLineEdit.Password)
                    if ok2 and password:
                        try:
                            send_email_smtp(gmail, password, email, self.selected_invoice_no, 'Please find the invoice attached.', attachments=[file_path])
                            QMessageBox.information(self, "Success", "Invoice generated, downloaded, and emailed")
                        except Exception as e:
                            QMessageBox.warning(self, "Email Error", f"Failed to send email: {str(e)}")
                            QMessageBox.information(self, "Success", "Invoice generated and downloaded")
                    else:
                        QMessageBox.information(self, "Success", "Invoice generated and downloaded")
                else:
                    QMessageBox.information(self, "Success", "Invoice generated and downloaded")
            else:
                QMessageBox.information(self, "Success", "Invoice generated and downloaded")

            self.form_widget.hide()
            self.load_invoices()

        else:
            # ---------- ADD MODE ----------
            import time
            invoice_no = f"INV{int(time.time())}"
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute("""
            INSERT INTO invoices (
                invoice_no, company_name, project, engineer_name,
                visit_start, visit_end, days, per_day_cost, gst_percent,
                total_amount, ticket_no, billing_status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                invoice_no, company, project, engineer,
                start, end, days, per_day, gst,
                total, ticket or None, 'Completed' if ticket else 'Pending', created_at
            ))

            conn.commit()

            if ticket:
                file_path = self.generate_pdf(invoice_no)
                if email:
                    gmail, ok = QInputDialog.getText(self, 'Gmail', 'Enter your Gmail address:')
                    if ok and gmail:
                        if '@' not in gmail:
                            gmail += '@gmail.com'
                        password, ok2 = QInputDialog.getText(self, 'App Password', 'Enter your Gmail app password:', QLineEdit.Password)
                        if ok2 and password:
                            try:
                                send_email_smtp(gmail, password, email, invoice_no, 'Please find the invoice attached.', attachments=[file_path])
                                QMessageBox.information(self, "Success", "Invoice generated, downloaded, and emailed")
                            except Exception as e:
                                QMessageBox.warning(self, "Email Error", f"Failed to send email: {str(e)}")
                                QMessageBox.information(self, "Success", "Invoice generated and downloaded")
                        else:
                            QMessageBox.information(self, "Success", "Invoice generated and downloaded")
                    else:
                        QMessageBox.information(self, "Success", "Invoice generated and downloaded")
                else:
                    QMessageBox.information(self, "Success", "Invoice generated and downloaded")
            else:
                QMessageBox.information(self, "Saved", "Invoice details saved")

            self.form_widget.hide()
            self.load_invoices()

    # ---------------- PAYMENT UPDATE ----------------

    def update_payment_status(self, row, col):

        if col != 11:
            return

        invoice_no = self.table.item(row, 0).text()
        current = self.table.item(row, 11).text()

        new = "Paid" if current == "Unpaid" else "Unpaid"

        conn = self.get_conn()
        cur = conn.cursor()

        cur.execute("UPDATE invoices SET payment_status=? WHERE invoice_no=?",
                    (new, invoice_no))

        conn.commit()
        conn.close()

        self.load_invoices()

    # ---------------- PDF ----------------

    def generate_pdf(self, invoice_no):

        folder = "invoices"
        os.makedirs(folder, exist_ok=True)

        file_path = os.path.join(folder, f"{invoice_no}.pdf")

        conn = self.get_conn()
        cur = conn.cursor()

        cur.execute("SELECT * FROM invoices WHERE invoice_no=?", (invoice_no,))
        data = cur.fetchone()

        conn.close()

        c = canvas.Canvas(file_path, pagesize=A4)

        y = 800

        labels = [
            "Invoice No", "Company", "Project", "Engineer",
            "Start Date", "End Date", "Days",
            "Per Day Cost", "GST %",
            "Total Amount", "Ticket No"
        ]

        for i in range(len(labels)):
            c.drawString(50, y, f"{labels[i]}: {data[i]}")
            y -= 25

        c.save()

        os.startfile(file_path)

        return file_path
