class OrderItem:
    """Represent a single line item inside a customer order."""

    def __init__(self, code, name, qty, unit_price, line_total=None):
        self.code = str(code)
        self.name = str(name)
        self.qty = int(qty)
        self.unit_price = float(unit_price)
        self.line_total = (
            float(line_total) if line_total is not None else self.unit_price * self.qty
        )


class Order:
    """Represent a completed customer order and its billing totals."""

    def __init__(self, order_no, items, subtotal, discount, grand_total):
        self.order_no = int(order_no)
        self.items = list(items)
        self.subtotal = float(subtotal)
        self.discount = float(discount)
        self.grand_total = float(grand_total)
