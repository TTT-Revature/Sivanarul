CATEGORIES = ("Textbooks", "Novels", "Notebooks", "Reference")


class CopiesUnavailableError(Exception):
    """Raised when a requested quantity exceeds available stock."""


class Book:
    """Represent a book in the store inventory."""

    def __init__(self, code, name, category, price, stock):
        self.code = str(code)
        self.name = str(name)
        self.category = str(category)
        self.price = float(price)
        self.stock = int(stock)

    def is_available(self, quantity):
        """Return True if the requested positive quantity is in stock."""
        return 0 < quantity <= self.stock

    def reduce_stock(self, quantity):
        """Decrease available stock by quantity or raise CopiesUnavailableError."""
        if not self.is_available(quantity):
            raise CopiesUnavailableError(f"Only {self.stock} copies available.")
        self.stock -= quantity
