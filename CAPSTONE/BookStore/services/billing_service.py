from models.book import CopiesUnavailableError
from models.order import Order, OrderItem


class BillingService:
    """Validate carts, compute totals, persist orders, and update stock."""

    def __init__(self, inventory_service, order_repository):
        self.inventory_service = inventory_service
        self.order_repository = order_repository

    def place_order(self, cart):
        """Create and persist an Order from the cart, then reduce inventory stock."""
        if not cart.items:
            raise ValueError("Your cart is empty.")

        order_items = []
        for code, quantity in cart.items.items():
            book = self.inventory_service.find_book(code)
            if book is None:
                raise LookupError(f"Book {code} is no longer available.")
            if not book.is_available(quantity):
                raise CopiesUnavailableError(
                    f"Insufficient stock for {book.name}. Available: {book.stock}"
                )
            order_items.append(
                OrderItem(
                    code=book.code,
                    name=book.name,
                    qty=quantity,
                    unit_price=book.price,
                )
            )

        subtotal = cart.calculate_subtotal(self.inventory_service)
        discount = cart.calculate_discount(subtotal)
        grand_total = subtotal - discount
        order_no = self.order_repository.next_order_number()

        order = Order(
            order_no=order_no,
            items=order_items,
            subtotal=subtotal,
            discount=discount,
            grand_total=grand_total,
        )

        self.order_repository.save_order(order)
        for item in order_items:
            self.inventory_service.find_book(item.code).reduce_stock(item.qty)
        self.inventory_service.save_inventory()
        cart.clear()
        return order
