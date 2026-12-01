
import csv
import os
from datetime import datetime
class CopiesUnavailableError(Exception):
    """Raised when a cart quantity exceeds available stock."""
    pass
class Book: 
    """Represent a book in the store inventory."""
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)
   
    def is_available(self, quantity):
        return quantity > 0 and quantity <= self.stock

    def reduce_stock(self, quantity):
        if not self.is_available(quantity):
            raise CopiesUnavailableError(f"Only {self.stock} copies available.")
        self.stock -= quantity
class Cart:
    """Store the quantities chosen by a customer."""
    def __init__(self):
        self.items = {}
  
    def add(self, book, quantity):
        current_qty = self.items.get(book.code, 0)
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if current_qty + quantity > book.stock:
            raise CopiesUnavailableError(f"Only {book.stock} copies available."
            )
        self.items[book.code] = current_qty + quantity
    
    def update(self, book, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > book.stock:
            raise CopiesUnavailableError(f"Only {book.stock} copies available.")
        self.items[book.code] = quantity
    
    def remove(self, code):
        if code in self.items:
            del self.items[code]
   
    def calculate_subtotal(self, bookstore):
        total = 0
        for code, quantity in self.items.items():
            book = bookstore.find_book(code)
            total += book.price * quantity
        return total
    
    def total_quantity(self):
        return sum(self.items.values())
    
    def calculate_discount(self, subtotal):
        if self.total_quantity() >= 5:
            return subtotal * 0.10
        return 0
    
    def clear(self):
        self.items.clear()
class Bookstore:
    """Manage inventory, persistence and sales reporting."""
    def __init__(self):
        self.books = {}
        project_directory = os.path.dirname(os.path.abspath(__file__))
        self.orders_file = os.path.join(project_directory, "orders.csv")
        self.books_file = os.path.join(project_directory, "books.csv")
        self.load_books()
        self.create_orders_file()
    
    def load_books(self):
        try:
            with open(self.books_file, "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    book = Book(
                        row["code"],
                        row["name"],
                        row["category"],
                        row["price"],
                        row["stock"]
                    )
                    self.books[book.code] = book
            print("Book list loaded successfully.")
        except FileNotFoundError:
            print("books.csv not found. Starting with an empty book list.")
            self.save_books()
        except (ValueError, KeyError) as error:
            print("Error reading books.csv:", error)
    
    def save_books(self):
        with open(self.books_file, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "code", "name", "category", "price", "stock"
            ])
            for book in self.books.values():
                writer.writerow([
                    book.code,
                    book.name,
                    book.category,
                    book.price,
                    book.stock
                ])
    def create_orders_file(self):
        if not os.path.exists(self.orders_file):
            with open(self.orders_file, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "order_no", "code", "name",
                    "qty", "unit_price", "line_total"
                ])

   
    def find_book(self, code):
        return self.books.get(code)
    def add_book(self, book):
        if book.code in self.books:
            print("Item code already exists.")
            return
        self.books[book.code] = book
        self.save_books()
        print("Book added successfully.")
    def update_book(self, code, price=None, stock=None):
        book = self.find_book(code)
        if book is None:
            print("Book not found.")
            return
        if price is not None:
            if price <= 0:
                print("Price must be greater than zero.")
                return
        if stock is not None:
            if stock < 0:
                print("Stock cannot be negative.")
                return
        if price is not None:
            book.price = price
        if stock is not None:
            book.stock = stock
        self.save_books()
        print("Book updated successfully.")
    def remove_book(self, code):
        if code not in self.books:
            print("Book not found.")
            return
        del self.books[code]
        self.save_books()
        print("Book removed successfully.")

    def display_books(self):
        categories = ["Textbooks", "Novels", "Notebooks", "Reference"]
        print("\n========== BOOK LIST ==========")
        for category in categories:
            print(f"\n--- {category} ---")
            found = False
            for book in self.books.values():
                if book.category == category:
                    found = True
                    status = (
                        "Out of stock"
                        if book.stock == 0
                        else f"Stock: {book.stock}"
                    )

                    print(f"{book.code} | {book.name} | "f"Rs.{book.price:.2f} | {status}")
            if not found:
                print("No books available.")

    def search_books(self, keyword):
        results = []
        for book in self.books.values():
            if keyword.lower() in book.name.lower():
                results.append(book)
        if not results:
            print("No matching books found.")
        else:
            for book in results:
                print(f"{book.code} | {book.name} | " f"Rs.{book.price:.2f} | Stock: {book.stock}")

    def low_stock_report(self):
        print("\n========== LOW STOCK REPORT ==========")
        found = False
        for book in self.books.values():
            if book.stock < 5:
                found = True
                status = "Out of stock" if book.stock == 0 else book.stock
                print(f"{book.code} | {book.name} | "
                    f"Remaining: {status}"
                )
        if not found:
            print("No low-stock books.")
    def sales_summary(self):
        orders = set()
        sales = 0
        quantities = {}
        try:
            with open(self.orders_file, "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    order_no = row["order_no"]
                    code = row["code"]
                    qty = int(row["qty"])
                    line_total = float(row["line_total"])
                    orders.add(order_no)
                    sales += line_total
                    if code not in quantities:
                        quantities[code] = {
                            "name": row["name"],
                            "qty": 0
                        }
                    quantities[code]["qty"] += qty
        except FileNotFoundError:
            print("Orders file not found.")
            return
        except (ValueError, KeyError, OSError) as error:
            print("Could not read sales data:", error)
            return
        print("\n========== SALES SUMMARY ==========")
        print("Number of orders:", len(orders))
        print(f"Total sales: Rs.{sales:.2f}")
        print("\nTop 3 Best-Selling Items:")
        top_items = sorted(
            quantities.items(),
            key=lambda item: item[1]["qty"],
            reverse=True
        )

        for code, details in top_items[:3]:
            print(
                f"{details['name']} - "
                f"{details['qty']} copies"
            )
    def next_order_number(self):
        highest = 4000
        try:
            with open(self.orders_file, "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        highest = max(highest, int(row["order_no"]))
                    except (ValueError, KeyError):
                        continue
        except (FileNotFoundError, OSError):
            pass
        return highest + 1
    def save_order(self, order_no, cart):
        with open(self.orders_file, "a", newline="") as file:
            writer = csv.writer(file)
            for code, quantity in cart.items.items():
                book = self.find_book(code)
                line_total = book.price * quantity
                writer.writerow([
                    order_no,
                    book.code,
                    book.name,
                    quantity,
                    book.price,
                    line_total
                ])
def get_text(message):
    while True:
        try:
            value = input(message).strip()
            if value:
                return value
            print("This field cannot be blank.")
        except EOFError:
            raise

def get_integer(message):
    while True:
        try:
            value = int(input(message))
            return value
        except ValueError:
            print("Please enter a whole number.")
        except EOFError:
            raise

def get_positive_float(message):
    while True:
        try:
            value = float(input(message))
            if value <= 0:
                print("Value must be greater than zero.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")
        except EOFError:
            raise

def staff_menu(bookstore):
    while True:
        print("\n========== STAFF MENU ==========")
        print("1. Add Book")
        print("2. Update Book")
        print("3. Remove Book")
        print("4. View Book List")
        print("5. Low Stock Report")
        print("6. Sales Summary")
        print("7. Back")
        choice = get_integer("Enter choice: ")
        if choice == 1:
            add_book_option(bookstore)
        elif choice == 2:
            update_book_option(bookstore)
        elif choice == 3:
            remove_book_option(bookstore)
        elif choice == 4:
            bookstore.display_books()
        elif choice == 5:
            bookstore.low_stock_report()
        elif choice == 6:
            bookstore.sales_summary()
        elif choice == 7:
            break
        else:
            print("Invalid choice. Please try again.")
def add_book_option(bookstore):
    print("\n--- Add New Book ---")
    code = get_text("Item code: ").upper()
    if code in bookstore.books:
        print("Item code already exists.")
        return
    name = get_text("Book name: ")
    categories = ["Textbooks", "Novels", "Notebooks", "Reference"]
    print("Categories:", ", ".join(categories))
    while True:
        category = get_text("Category: ").title()
        if category in categories:
            break
        print("Invalid category. Please select a valid category.")
    price = get_positive_float("Price: ")
    while True:
        stock = get_integer("Stock: ")
        if stock >= 0:
            break
        print("Stock cannot be negative.")
    book = Book(code, name, category, price, stock)
    bookstore.add_book(book)

def update_book_option(bookstore):
    code = get_text("Enter item code: ").upper()
    book = bookstore.find_book(code)
    if book is None:
        print("Book not found.")
        return
    print("1. Update price")
    print("2. Update stock")
    print("3. Update both")
    choice = get_integer("Enter choice: ")
    if choice == 1:
        price = get_positive_float("New price: ")
        bookstore.update_book(code, price=price)
    elif choice == 2:
        stock = get_integer("New stock: ")
        if stock < 0:
            print("Stock cannot be negative.")
            return
        bookstore.update_book(code, stock=stock)
    elif choice == 3:
        price = get_positive_float("New price: ")
        stock = get_integer("New stock: ")
        if stock < 0:
            print("Stock cannot be negative.")
            return
        bookstore.update_book(
            code, price=price, stock=stock
        )
    else:
        print("Invalid choice.")

def remove_book_option(bookstore):
    code = get_text("Enter item code: ").upper()
    book = bookstore.find_book(code)
    if book is None:
        print("Book not found.")
        return
    print("Selected book:", book.name)
    confirmation = input("Are you sure? (yes/no): ").strip().lower()
    if confirmation == "yes":
        bookstore.remove_book(code)
    else:
        print("Removal cancelled.")

def customer_menu(bookstore):
    cart = Cart()
    while True:
        print("\n========== CUSTOMER MENU ==========")
        print("1. View Books")
        print("2. Search Books")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Place Order")
        print("6. Back")
        choice = get_integer("Enter choice: ")
        if choice == 1:
            bookstore.display_books()
        elif choice == 2:
            keyword = get_text("Enter book name: ")
            bookstore.search_books(keyword)
        elif choice == 3:
            add_to_cart(bookstore, cart)
        elif choice == 4:
            view_cart(bookstore, cart)
        elif choice == 5:
            place_order(bookstore, cart)
        elif choice == 6:
            break
        else:
            print("Invalid choice. Please try again.")

def add_to_cart(bookstore, cart):
    code = get_text("Item code: ").upper()
    book = bookstore.find_book(code)
    if book is None:
        print("Book not found.")
        return
    if book.stock == 0:
        print(f"Sorry, {book.name} has no copies left.")
        return
    quantity = get_integer("Quantity: ")
    try:
        cart.add(book, quantity)
        print(f"Added {quantity} x {book.name} to your cart.")
    except CopiesUnavailableError as error:
        print(error)
    except ValueError as error:
        print(error)

def view_cart(bookstore, cart):
    print("\n========== YOUR CART ==========")
    if not cart.items:
        print("Your cart is empty.")
        return
    for code, quantity in cart.items.items():
        book = bookstore.find_book(code)
        if book:
            total = book.price * quantity
            print(
                f"{book.name} | {quantity} x "
                f"{book.price:.2f} = Rs.{total:.2f}"
            )
    subtotal = cart.calculate_subtotal(bookstore)
    print(f"Subtotal: Rs.{subtotal:.2f}")
    print("1. Change quantity")
    print("2. Remove item")
    print("3. Back")
    choice = get_integer("Enter choice: ")
    if choice == 1:
        update_cart_option(bookstore, cart)
    elif choice == 2:
        code = get_text("Enter item code: ").upper()
        if code in cart.items:
            cart.remove(code)
            print("Item removed.")
        else:
            print("Item not found in cart.")
    elif choice != 3:
        print("Invalid choice.")
def update_cart_option(bookstore, cart):
    code = get_text("Enter item code: ").upper()
    if code not in cart.items:
        print("Item not found in cart.")
        return
    book = bookstore.find_book(code)
    quantity = get_integer("Enter new quantity: ")
    try:
        cart.update(book, quantity)
        print("Cart updated successfully.")
    except CopiesUnavailableError as error:
        print(error)
    except ValueError as error:
        print(error)

def place_order(bookstore, cart):
    if not cart.items:
        print("Your cart is empty.")
        return
    for code, quantity in cart.items.items():
        book = bookstore.find_book(code)
        if book is None:
            print(f"Book {code} is no longer available.")
            return
        if not book.is_available(quantity):
            print(
                f"Insufficient stock for {book.name}. "
                f"Available: {book.stock}"
            )
            return

    subtotal = cart.calculate_subtotal(bookstore)
    discount = cart.calculate_discount(subtotal)
    grand_total = subtotal - discount
    order_no = bookstore.next_order_number()
    try:
        bookstore.save_order(order_no, cart)
        for code, quantity in cart.items.items():
            bookstore.find_book(code).reduce_stock(quantity)
        bookstore.save_books()
    except (OSError, CopiesUnavailableError) as error:
        print("Order could not be completed:", error)
        return
    print("\n========== BookNest Bill ==========")
    print("Order No:", order_no)
    for code, quantity in cart.items.items():
        book = bookstore.find_book(code)
        line_total = book.price * quantity
        print(
            f"{book.name:25} "
            f"{quantity} x {book.price:.2f} "
            f"Rs.{line_total:.2f}"
        )
    print("-----------------------------------")
    print(f"Subtotal:             Rs.{subtotal:.2f}")
    print(f"Bulk discount (10%): -Rs.{discount:.2f}")
    print("-----------------------------------")
    print(f"Grand Total:          Rs.{grand_total:.2f}")
    print("-----------------------------------")
    print("Thank you! Happy reading.")
    cart.clear()

def main():
    try:
        bookstore = Bookstore()
        while True:
            print("\n========== BookNest ==========")
            print("1. Staff")
            print("2. Customer")
            print("3. Exit")
            choice = get_integer("Enter choice: ")
            if choice == 1:
                staff_login(bookstore)
            elif choice == 2:
                customer_menu(bookstore)
            elif choice == 3:
                print("Thank you for visiting BookNest.")
                break
            else:
                print("Invalid choice. Please try again.")
    except EOFError:
        print("\nNo more input available. Closing BookNest.")


def staff_login(bookstore):
    correct_password = "Siva5107"
    for attempt in range(3):
        try:
            password = input("Enter staff password: ").strip()
        except EOFError:
            print("\nNo more input available. Returning to main menu.")
            return
        if password == correct_password:
            print("Login successful.")
            staff_menu(bookstore)
            return
        remaining = 2 - attempt
        if remaining > 0:
            print(f"Incorrect password. {remaining} attempts remaining.")
    print("Maximum attempts reached. Returning to main menu.")
if __name__ == "__main__":
    main()