class SalesService:
    """Compute sales metrics and best-selling items from persisted orders."""

    def __init__(self, order_repository):
        self.order_repository = order_repository

    def get_sales_summary(self):
        """Return total order count, total revenue, and top 3 selling items."""
        records = self.order_repository.load_order_records()
        orders = set()
        total_sales = 0.0
        quantities = {}

        for order_no, item in records:
            orders.add(order_no)
            total_sales += item.line_total
            if item.code not in quantities:
                quantities[item.code] = {"name": item.name, "qty": 0}
            quantities[item.code]["qty"] += item.qty

        top_items = sorted(
            quantities.items(),
            key=lambda entry: entry[1]["qty"],
            reverse=True,
        )[:3]

        return {
            "order_count": len(orders),
            "total_sales": total_sales,
            "top_items": top_items,
        }
