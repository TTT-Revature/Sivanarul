from models.book import CATEGORIES, Book
from ui.input_helpers import (
    display_books,
    get_integer,
    get_positive_float,
    get_staff_password,
    get_text,
)


def staff_login(inventory_service, sales_service):
    """Authenticate staff against STAFF_PASSWORD from .env (max 3 attempts)."""
    correct_password = get_staff_password()
    if not correct_password:
        print("Staff password is not configured in .env.")
        return

    for attempt in range(3):
        try:
            password = input("Enter staff password: ").strip()
        except EOFError:
            print("\nNo more input available. Returning to main menu.")
            return
        if password == correct_password:
            print("Login successful.")
            staff_menu(inventory_service, sales_service)
            return
        remaining = 2 - attempt
        if remaining > 0:
            print(f"Incorrect password. {remaining} attempts remaining.")
    print("Maximum attempts reached. Returning to main menu.")


def staff_menu(inventory_service, sales_service):
    """Run the interactive staff management menu."""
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
            add_book_option(inventory_service)
        elif choice == 2:
            update_book_option(inventory_service)
        elif choice == 3:
            remove_book_option(inventory_service)
        elif choice == 4:
            display_books(inventory_service)
        elif choice == 5:
            low_stock_report_option(inventory_service)
        elif choice == 6:
            sales_summary_option(sales_service)
        elif choice == 7:
            break
        else:
            print("Invalid choice. Please try again.")


def add_book_option(inventory_service):
    """Prompt staff for new book details and add it to inventory."""
    print("\n--- Add New Book ---")
    code = get_text("Item code: ").upper()
    if inventory_service.find_book(code) is not None:
        print("Item code already exists.")
        return
    name = get_text("Book name: ")
    print("Categories:", ", ".join(CATEGORIES))
    while True:
        category = get_text("Category: ").title()
        if category in CATEGORIES:
            break
        print("Invalid category. Please select a valid category.")
    price = get_positive_float("Price: ")
    while True:
        stock = get_integer("Stock: ")
        if stock >= 0:
            break
        print("Stock cannot be negative.")
    _, message = inventory_service.add_book(Book(code, name, category, price, stock))
    print(message)


def update_book_option(inventory_service):
    """Prompt staff to update price and/or stock of an existing book."""
    code = get_text("Enter item code: ").upper()
    if inventory_service.find_book(code) is None:
        print("Book not found.")
        return
    print("1. Update price")
    print("2. Update stock")
    print("3. Update both")
    choice = get_integer("Enter choice: ")
    if choice == 1:
        price = get_positive_float("New price: ")
        _, message = inventory_service.update_book(code, price=price)
        print(message)
    elif choice == 2:
        stock = get_integer("New stock: ")
        _, message = inventory_service.update_book(code, stock=stock)
        print(message)
    elif choice == 3:
        price = get_positive_float("New price: ")
        stock = get_integer("New stock: ")
        _, message = inventory_service.update_book(code, price=price, stock=stock)
        print(message)
    else:
        print("Invalid choice.")


def remove_book_option(inventory_service):
    """Prompt for confirmation and remove a book from inventory."""
    code = get_text("Enter item code: ").upper()
    book = inventory_service.find_book(code)
    if book is None:
        print("Book not found.")
        return
    print("Selected book:", book.name)
    confirmation = input("Are you sure? (yes/no): ").strip().lower()
    if confirmation == "yes":
        _, message = inventory_service.remove_book(code)
        print(message)
    else:
        print("Removal cancelled.")


def low_stock_report_option(inventory_service):
    """Display books whose stock is below 5 copies."""
    print("\n========== LOW STOCK REPORT ==========")
    low_stock_books = inventory_service.get_low_stock_books()
    if not low_stock_books:
        print("No low-stock books.")
        return
    for book in low_stock_books:
        status = "Out of stock" if book.stock == 0 else book.stock
        print(f"{book.code} | {book.name} | Remaining: {status}")


def sales_summary_option(sales_service):
    """Display overall order count, sales total, and top 3 selling items."""
    try:
        summary = sales_service.get_sales_summary()
    except FileNotFoundError:
        print("Orders file not found.")
        return
    except (ValueError, KeyError, OSError) as error:
        print("Could not read sales data:", error)
        return

    print("\n========== SALES SUMMARY ==========")
    print("Number of orders:", summary["order_count"])
    print(f"Total sales: Rs.{summary['total_sales']:.2f}")
    print("\nTop 3 Best-Selling Items:")
    for _, details in summary["top_items"]:
        print(f"{details['name']} - {details['qty']} copies")
