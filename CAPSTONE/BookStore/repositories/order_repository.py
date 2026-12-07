import csv
import os

from models.order import OrderItem


class OrderRepository:
    """Handle persistence and retrieval of customer orders in a CSV file."""

    HEADER = ["order_no", "code", "name", "qty", "unit_price", "line_total"]

    def __init__(self, orders_file=None):
        if orders_file is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            orders_file = os.path.join(base_dir, "data", "orders.csv")
        self.orders_file = orders_file
        self.ensure_orders_file()

    def ensure_orders_file(self):
        """Create the orders CSV with header if it does not yet exist."""
        if not os.path.exists(self.orders_file):
            os.makedirs(os.path.dirname(self.orders_file), exist_ok=True)
            with open(self.orders_file, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(self.HEADER)

    def next_order_number(self):
        """Return the next sequential order number based on existing orders."""
        highest = 4000
        try:
            with open(self.orders_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        highest = max(highest, int(row["order_no"]))
                    except (ValueError, KeyError):
                        continue
        except (FileNotFoundError, OSError):
            pass
        return highest + 1

    def save_order(self, order):
        """Append all line items of a completed Order to the CSV file."""
        self.ensure_orders_file()
        with open(self.orders_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for item in order.items:
                writer.writerow([
                    order.order_no,
                    item.code,
                    item.name,
                    item.qty,
                    item.unit_price,
                    item.line_total,
                ])

    def load_order_records(self):
        """Return a list of (order_no, OrderItem) tuples from orders CSV."""
        records = []
        with open(self.orders_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                item = OrderItem(
                    code=row["code"],
                    name=row["name"],
                    qty=row["qty"],
                    unit_price=row["unit_price"],
                    line_total=row["line_total"],
                )
                records.append((row["order_no"], item))
        return records
