from datetime import datetime

# ==========================
# BANK ACCOUNT CLASS
# ==========================

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited Successfully!")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance -= amount
            print("Withdrawal Successful!")

    def display_balance(self):
        print("Current Balance =", self.balance)


# ==========================
# LIBRARY MANAGEMENT CLASS
# ==========================

class Library:
    def __init__(self):
        self.books = ["Python", "Java", "C++"]

    def add_book(self, book):
        self.books.append(book)
        print("Book Added!")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print("Book Removed!")
        else:
            print("Book Not Found")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print("Book Issued!")
        else:
            print("Book Not Available")

    def return_book(self, book):
        self.books.append(book)
        print("Book Returned!")

    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            print("-", book)


# ==========================
# CALCULATOR CLASS
# ==========================

class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Cannot divide by zero"


# ==========================
# PRODUCT CLASS
# ==========================

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


# ==========================
# BILL CLASS
# ==========================

class Bill:
    TAX = 0.18

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def generate_bill(self):

        total = 0

        print("\n========== BILL ==========")
        print("Date:", datetime.now())

        print("\nName\tPrice\tQty\tAmount")

        for product in self.products:
            amount = product.price * product.quantity
            total += amount

            print(
                f"{product.name}\t{product.price}\t{product.quantity}\t{amount}"
            )

        tax = total * self.TAX
        final_total = total + tax

        print("\nSubtotal =", total)
        print("Tax (18%) =", round(tax, 2))
        print("Final Total =", round(final_total, 2))
        print("==========================")


# ==========================
# OBJECTS
# ==========================

bank = BankAccount(5000)
library = Library()
calculator = Calculator()


# ==========================
# BANK MENU
# ==========================

def bank_menu():

    while True:

        print("\n===== BANK ACCOUNT =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Balance")
        print("4. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            amount = float(input("Enter Amount: "))
            bank.deposit(amount)

        elif choice == "2":
            amount = float(input("Enter Amount: "))
            bank.withdraw(amount)

        elif choice == "3":
            bank.display_balance()

        elif choice == "4":
            break


# ==========================
# LIBRARY MENU
# ==========================

def library_menu():

    while True:

        print("\n===== LIBRARY =====")
        print("1. View Books")
        print("2. Add Book")
        print("3. Remove Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            library.display_books()

        elif choice == "2":
            book = input("Book Name: ")
            library.add_book(book)

        elif choice == "3":
            book = input("Book Name: ")
            library.remove_book(book)

        elif choice == "4":
            book = input("Book Name: ")
            library.issue_book(book)

        elif choice == "5":
            book = input("Book Name: ")
            library.return_book(book)

        elif choice == "6":
            break


# ==========================
# CALCULATOR MENU
# ==========================

def calculator_menu():

    try:
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))

        print("\n1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")

        ch = input("Choose Operation: ")

        if ch == "1":
            print("Result =", calculator.add(a, b))

        elif ch == "2":
            print("Result =", calculator.subtract(a, b))

        elif ch == "3":
            print("Result =", calculator.multiply(a, b))

        elif ch == "4":
            print("Result =", calculator.divide(a, b))

    except ValueError:
        print("Invalid Input!")


# ==========================
# BILLING SYSTEM
# ==========================

def billing_menu():

    bill = Bill()

    n = int(input("Number of Products: "))

    for i in range(n):

        print("\nProduct", i + 1)

        name = input("Name: ")
        price = float(input("Price: "))
        qty = int(input("Quantity: "))

        product = Product(name, price, qty)

        bill.add_product(product)

    bill.generate_bill()


# ==========================
# MAIN MENU
# ==========================

while True:

    print("\n========== WEEK 3 PROJECT ==========")
    print("1. Bank Account")
    print("2. Library Management")
    print("3. Calculator")
    print("4. Billing System")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        bank_menu()

    elif choice == "2":
        library_menu()

    elif choice == "3":
        calculator_menu()

    elif choice == "4":
        billing_menu()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
