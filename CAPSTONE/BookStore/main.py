import os

from repositories.book_repository import BookRepository
from repositories.order_repository import OrderRepository
from services.billing_service import BillingService
from services.inventory_service import InventoryService
from services.sales_service import SalesService
from ui.customer_menu import customer_menu
from ui.input_helpers import get_integer, load_env_file
from ui.staff_menu import staff_login


def main():
    """Initialize BookNest services and launch the main CLI menu."""
    load_env_file()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    book_repo = BookRepository(os.path.join(base_dir, "data", "books.csv"))
    order_repo = OrderRepository(os.path.join(base_dir, "data", "orders.csv"))

    try:
        inventory_service = InventoryService(book_repo)
        billing_service = BillingService(inventory_service, order_repo)
        sales_service = SalesService(order_repo)

        while True:
            print("\n========== BookNest ==========")
            print("1. Staff")
            print("2. Customer")
            print("3. Exit")
            choice = get_integer("Enter choice: ")
            if choice == 1:
                staff_login(inventory_service, sales_service)
            elif choice == 2:
                customer_menu(inventory_service, billing_service)
            elif choice == 3:
                print("Thank you for visiting BookNest.")
                break
            else:
                print("Invalid choice. Please try again.")
    except EOFError:
        print("\nNo more input available. Closing BookNest.")


if __name__ == "__main__":
    main()
