import csv
import os

from models.book import Book


class BookRepository:
    """Handle persistence of books inventory in a CSV file."""

    HEADER = ["code", "name", "category", "price", "stock"]

    def __init__(self, books_file=None):
        if books_file is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            books_file = os.path.join(base_dir, "data", "books.csv")
        self.books_file = books_file

    def load_books(self):
        """Load books from CSV keyed by book code."""
        books = {}
        try:
            with open(self.books_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    book = Book(
                        row["code"],
                        row["name"],
                        row["category"],
                        row["price"],
                        row["stock"],
                    )
                    books[book.code] = book
            print("Book list loaded successfully.")
        except FileNotFoundError:
            print("books.csv not found. Starting with an empty book list.")
            self.save_books(books)
        except (ValueError, KeyError, OSError) as error:
            print("Error reading books.csv:", error)
        return books

    def save_books(self, books):
        """Write all books in memory back to the CSV file."""
        os.makedirs(os.path.dirname(self.books_file), exist_ok=True)
        with open(self.books_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(self.HEADER)
            for book in books.values():
                writer.writerow([
                    book.code,
                    book.name,
                    book.category,
                    book.price,
                    book.stock,
                ])
