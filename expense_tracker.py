import sys
import csv
import os
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox,
    QTableWidget, QTableWidgetItem, QMessageBox
)
from PyQt5.QtCore import Qt

DATA_FILE = "expenses.csv"

class ExpenseTracker(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("💰 Personal Expense Tracker")
        self.setGeometry(300, 100, 600, 400)
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout()

        # Input Row
        input_layout = QHBoxLayout()
        self.date_input = QLineEdit(datetime.now().strftime("%Y-%m-%d"))
        self.category_input = QComboBox()
        self.category_input.addItems(["Food","Transport","Entertainment","Bills","Other"])
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Amount")
        self.note_input = QLineEdit()
        self.note_input.setPlaceholderText("Note (optional)")
        self.add_btn = QPushButton("Add Expense")
        self.add_btn.clicked.connect(self.add_expense)

        input_layout.addWidget(QLabel("Date:"))
        input_layout.addWidget(self.date_input)
        input_layout.addWidget(QLabel("Category:"))
        input_layout.addWidget(self.category_input)
        input_layout.addWidget(QLabel("Amount:"))
        input_layout.addWidget(self.amount_input)
        input_layout.addWidget(QLabel("Note:"))
        input_layout.addWidget(self.note_input)
        input_layout.addWidget(self.add_btn)

        layout.addLayout(input_layout)

        # Table for transactions
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Date", "Category", "Amount", "Note"])
        layout.addWidget(self.table)

        # Summary
        self.summary_label = QLabel("Total Spent: 0")
        layout.addWidget(self.summary_label)

        self.setLayout(layout)

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            # create file with header
            with open(DATA_FILE, mode="w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Date","Category","Amount","Note"])
        self.refresh_table()

    def refresh_table(self):
        rows = []
        with open(DATA_FILE, mode="r", newline="") as f:
            reader = csv.reader(f)
            next(reader)  # skip header
            for row in reader:
                rows.append(row)
        self.table.setRowCount(len(rows))
        total = 0.0
        for idx, row in enumerate(rows):
            date, cat, amt, note = row
            self.table.setItem(idx, 0, QTableWidgetItem(date))
            self.table.setItem(idx, 1, QTableWidgetItem(cat))
            self.table.setItem(idx, 2, QTableWidgetItem(amt))
            self.table.setItem(idx, 3, QTableWidgetItem(note))
            try:
                total += float(amt)
            except:
                pass
        self.summary_label.setText(f"Total Spent: {total:.2f}")

    def add_expense(self):
        date = self.date_input.text().strip()
        category = self.category_input.currentText()
        amount = self.amount_input.text().strip()
        note = self.note_input.text().strip()
        # basic validation
        if not date or not amount:
            QMessageBox.warning(self, "Input Error", "Date and Amount are required.")
            return
        try:
            float(amount)
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Amount must be a number.")
            return
        # write to file
        with open(DATA_FILE, mode="a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([date, category, amount, note])
        # clear inputs
        self.amount_input.clear()
        self.note_input.clear()
        # refresh table
        self.refresh_table()
        QMessageBox.information(self, "Success", "Expense added.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ExpenseTracker()
    window.show()
    sys.exit(app.exec_())
