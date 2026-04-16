import math
import json
import sqlite3
import re
import random
from datetime import datetime

# 1
class BankSystem:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS accounts 
                             (id INTEGER PRIMARY KEY, name TEXT, balance REAL)''')
        self.conn.commit()

    def create_account(self, name, initial_deposit):
        self.cursor.execute("INSERT INTO accounts (name, balance) VALUES (?, ?)", (name, initial_deposit))
        self.conn.commit()

    def withdraw(self, account_id, amount):
        self.cursor.execute("SELECT balance FROM accounts WHERE id=?", (account_id,))
        balance = self.cursor.fetchone()[0]
        if balance >= amount:
            new_balance = balance - amount
            self.cursor.execute("UPDATE accounts SET balance=? WHERE id=?", (new_balance, account_id))
            self.conn.commit()
            return True
        return False

    def deposit(self, account_id, amount):
        self.cursor.execute("UPDATE accounts SET balance = balance + ? WHERE id=?", (amount, account_id))
        self.conn.commit()

# 2
class InventoryManager:
    def __init__(self):
        self.products = {}

    def add_product(self, product_id, name, price, stock):
        self.products[product_id] = {'name': name, 'price': price, 'stock': stock}

    def update_stock(self, product_id, quantity):
        if product_id in self.products:
            self.products[product_id]['stock'] += quantity

    def generate_report(self):
        report = "ID | Name | Price | Stock\n"
        for pid, info in self.products.items():
            report += f"{pid} | {info['name']} | {info['price']} | {info['stock']}\n"
        return report

# 3
def analyze_log_file(log_data):
    error_pattern = re.compile(r"ERROR: (.*)")
    warning_pattern = re.compile(r"WARNING: (.*)")
    errors = error_pattern.findall(log_data)
    warnings = warning_pattern.findall(log_data)
    return {"error_count": len(errors), "warning_count": len(warnings), "details": errors}

# 4
class Library:
    def __init__(self):
        self.books = []
        self.members = {}

    def add_book(self, title, author, isbn):
        self.books.append({'title': title, 'author': author, 'isbn': isbn, 'available': True})

    def borrow_book(self, isbn, member_id):
        for book in self.books:
            if book['isbn'] == isbn and book['available']:
                book['available'] = False
                self.members[member_id] = self.members.get(member_id, []) + [isbn]
                return True
        return False

# 5
class MatrixMath:
    @staticmethod
    def multiply(A, B):
        result = [[sum(a * b for a, b in zip(A_row, B_col)) for B_col in zip(*B)] for A_row in A]
        return result

    @staticmethod
    def transpose(matrix):
        return [list(row) for row in zip(*matrix)]

# 6
class EmployeeSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp_id, name, position, salary):
        self.employees.append({'id': emp_id, 'name': name, 'position': position, 'salary': salary})

    def calculate_bonus(self, emp_id, percentage):
        for emp in self.employees:
            if emp['id'] == emp_id:
                return emp['salary'] * (percentage / 100)
        return 0

# 7
class EcommerceCart:
    def __init__(self):
        self.items = []

    def add_to_cart(self, product_name, price, quantity):
        self.items.append({'name': product_name, 'price': price, 'quantity': quantity})

    def calculate_total(self, tax_rate=0.08):
        subtotal = sum(item['price'] * item['quantity'] for item in self.items)
        return subtotal + (subtotal * tax_rate)

# 8
class StudentGradeSystem:
    def __init__(self):
        self.grades = {}

    def add_grade(self, student, subject, score):
        if student not in self.grades:
            self.grades[student] = {}
        self.grades[student][subject] = score

    def get_average(self, student):
        scores = self.grades[student].values()
        return sum(scores) / len(scores)

# 9
class CryptoSimulator:
    def __init__(self):
        self.prices = {"BTC": 60000, "ETH": 3000, "SOL": 150}

    def simulate_market(self):
        for coin in self.prices:
            change = random.uniform(-0.05, 0.05)
            self.prices[coin] *= (1 + change)

    def get_portfolio_value(self, holdings):
        total = 0
        for coin, amount in holdings.items():
            total += self.prices.get(coin, 0) * amount
        return total

# 10
class WeatherDataProcessor:
    def __init__(self, raw_data_json):
        self.data = json.loads(raw_data_json)

    def filter_by_temp(self, min_temp):
        return [city for city, temp in self.data.items() if temp > min_temp]

    def get_hottest_city(self):
        return max(self.data, key=self.data.get)
