from models.book import CopiesUnavailableError


class Cart:
    """Store item quantities selected by a customer."""

    BULK_DISCOUNT_MIN_QTY = 5
    BULK_DISCOUNT_RATE = 0.10

    def __init__(self):
        self.items = {}

    def add(self, book, quantity):
        """Add quantity of a book to the cart, enforcing stock limits."""
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        current_qty = self.items.get(book.code, 0)
        if current_qty + quantity > book.stock:
            raise CopiesUnavailableError(f"Only {book.stock} copies available.")
        self.items[book.code] = current_qty + quantity

    def update(self, book, quantity):
        """Set a new quantity for a book already in the cart."""
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > book.stock:
            raise CopiesUnavailableError(f"Only {book.stock} copies available.")
        self.items[book.code] = quantity

    def remove(self, code):
        """Remove a book from the cart if present."""
        self.items.pop(code, None)

    def calculate_subtotal(self, inventory_service):
        """Compute total price of all items in the cart before discount."""
        total = 0.0
        for code, quantity in self.items.items():
            book = inventory_service.find_book(code)
            if book is not None:
                total += book.price * quantity
        return total

    def total_quantity(self):
        """Return total number of copies across all cart items."""
        return sum(self.items.values())

    def calculate_discount(self, subtotal):
        """Apply bulk discount when total quantity reaches threshold."""
        if self.total_quantity() >= self.BULK_DISCOUNT_MIN_QTY:
            return subtotal * self.BULK_DISCOUNT_RATE
        return 0.0

    def clear(self):
        """Empty all items from the cart."""
        self.items.clear()
