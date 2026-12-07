from models.book import CopiesUnavailableError
from models.cart import Cart
from ui.input_helpers import display_books, get_integer, get_text


def customer_menu(inventory_service, billing_service):
    """Run the interactive customer shopping menu."""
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
            display_books(inventory_service)
        elif choice == 2:
            search_books_option(inventory_service)
        elif choice == 3:
            add_to_cart(inventory_service, cart)
        elif choice == 4:
            view_cart(inventory_service, cart)
        elif choice == 5:
            place_order_option(billing_service, cart)
        elif choice == 6:
            break
        else:
            print("Invalid choice. Please try again.")


def search_books_option(inventory_service):
    """Search books by title keyword and print matching results."""
    keyword = get_text("Enter book name: ")
    results = inventory_service.search_books(keyword)
    if not results:
        print("No matching books found.")
        return
    for book in results:
        print(f"{book.code} | {book.name} | Rs.{book.price:.2f} | Stock: {book.stock}")


def add_to_cart(inventory_service, cart):
    """Prompt customer for a book code and quantity and add it to the cart."""
    code = get_text("Item code: ").upper()
    book = inventory_service.find_book(code)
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
    except (CopiesUnavailableError, ValueError) as error:
        print(error)


def view_cart(inventory_service, cart):
    """Display cart items and handle quantity updates or item removal."""
    print("\n========== YOUR CART ==========")
    if not cart.items:
        print("Your cart is empty.")
        return
    for code, quantity in cart.items.items():
        book = inventory_service.find_book(code)
        if book is not None:
            total = book.price * quantity
            print(f"{book.name} | {quantity} x {book.price:.2f} = Rs.{total:.2f}")
    subtotal = cart.calculate_subtotal(inventory_service)
    print(f"Subtotal: Rs.{subtotal:.2f}")
    print("1. Change quantity")
    print("2. Remove item")
    print("3. Back")
    choice = get_integer("Enter choice: ")
    if choice == 1:
        update_cart_option(inventory_service, cart)
    elif choice == 2:
        code = get_text("Enter item code: ").upper()
        if code in cart.items:
            cart.remove(code)
            print("Item removed.")
        else:
            print("Item not found in cart.")
    elif choice != 3:
        print("Invalid choice.")


def update_cart_option(inventory_service, cart):
    """Update the quantity of an existing item in the customer's cart."""
    code = get_text("Enter item code: ").upper()
    if code not in cart.items:
        print("Item not found in cart.")
        return
    book = inventory_service.find_book(code)
    quantity = get_integer("Enter new quantity: ")
    try:
        cart.update(book, quantity)
        print("Cart updated successfully.")
    except (CopiesUnavailableError, ValueError) as error:
        print(error)


def place_order_option(billing_service, cart):
    """Submit cart to BillingService and print the formatted receipt."""
    try:
        order = billing_service.place_order(cart)
    except ValueError as error:
        print(error)
        return
    except LookupError as error:
        print(error)
        return
    except (OSError, CopiesUnavailableError) as error:
        print("Order could not be completed:", error)
        return

    print("\n========== BookNest Bill ==========")
    print("Order No:", order.order_no)
    for item in order.items:
        print(f"{item.name:25} {item.qty} x {item.unit_price:.2f} Rs.{item.line_total:.2f}")
    print("-----------------------------------")
    print(f"Subtotal:             Rs.{order.subtotal:.2f}")
    print(f"Bulk discount (10%): -Rs.{order.discount:.2f}")
    print("-----------------------------------")
    print(f"Grand Total:          Rs.{order.grand_total:.2f}")
    print("-----------------------------------")
    print("Thank you! Happy reading.")
