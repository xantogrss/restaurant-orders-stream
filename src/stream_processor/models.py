from typing import NamedTuple


class OrderItem(NamedTuple):
    order_id: int
    dish: str
    category: str
    price: float
    quantity: int

    @property
    def line_total(self) -> float:
        return self.price * self.quantity


class OrderSummary(NamedTuple):
    order_id: int
    total_amount: float
    items_count: int
    categories: tuple[str, ...]