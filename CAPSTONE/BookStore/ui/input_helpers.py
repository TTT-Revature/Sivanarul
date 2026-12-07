import os

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - fallback when python-dotenv is absent
    load_dotenv = None


def load_env_file():
    """Load environment variables from BookStore/.env if present."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env_path = os.path.join(base_dir, ".env")
    if load_dotenv is not None:
        load_dotenv(env_path)
        return
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def get_staff_password():
    """Load BookStore/.env and return the configured STAFF_PASSWORD."""
    load_env_file()
    return os.getenv("STAFF_PASSWORD")


def get_text(message):
    """Prompt until a non-empty trimmed string is entered."""
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be blank.")


def get_integer(message):
    """Prompt until a valid integer is entered."""
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a whole number.")


def get_positive_float(message):
    """Prompt until a strictly positive float is entered."""
    while True:
        try:
            value = float(input(message))
            if value <= 0:
                print("Value must be greater than zero.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def display_books(inventory_service):
    """Print all store books grouped by category."""
    grouped = inventory_service.list_by_category()
    print("\n========== BOOK LIST ==========")
    for category, books in grouped.items():
        print(f"\n--- {category} ---")
        if not books:
            print("No books available.")
            continue
        for book in books:
            status = "Out of stock" if book.stock == 0 else f"Stock: {book.stock}"
            print(f"{book.code} | {book.name} | Rs.{book.price:.2f} | {status}")
