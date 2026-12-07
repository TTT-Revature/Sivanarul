from models.book import CATEGORIES


class InventoryService:
    """Provide inventory lookup, updates, search, and low-stock queries."""

    def __init__(self, book_repository):
        self.book_repository = book_repository
        self.books = self.book_repository.load_books()

    def find_book(self, code):
        """Return a Book by its code, or None if not found."""
        return self.books.get(code)

    def save_inventory(self):
        """Persist current inventory state to the repository."""
        self.book_repository.save_books(self.books)

    def add_book(self, book):
        """Add a new book to inventory and persist it."""
        if book.code in self.books:
            return False, "Item code already exists."
        self.books[book.code] = book
        self.save_inventory()
        return True, "Book added successfully."

    def update_book(self, code, price=None, stock=None):
        """Validate and update price and/or stock for an existing book."""
        book = self.find_book(code)
        if book is None:
            return False, "Book not found."
        if price is not None and price <= 0:
            return False, "Price must be greater than zero."
        if stock is not None and stock < 0:
            return False, "Stock cannot be negative."
        if price is not None:
            book.price = float(price)
        if stock is not None:
            book.stock = int(stock)
        self.save_inventory()
        return True, "Book updated successfully."

    def remove_book(self, code):
        """Remove a book from inventory by code."""
        if code not in self.books:
            return False, "Book not found."
        del self.books[code]
        self.save_inventory()
        return True, "Book removed successfully."

    def list_by_category(self):
        """Group books by standard store categories."""
        grouped = {category: [] for category in CATEGORIES}
        for book in self.books.values():
            if book.category in grouped:
                grouped[book.category].append(book)
        return grouped

    def search_books(self, keyword):
        """Return books whose name matches keyword case-insensitively."""
        needle = keyword.lower()
        return [
            book for book in self.books.values() if needle in book.name.lower()
        ]

    def get_low_stock_books(self, threshold=5):
        """Return books whose stock count is strictly below threshold."""
        return [book for book in self.books.values() if book.stock < threshold]
