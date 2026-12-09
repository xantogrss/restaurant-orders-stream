from collections.abc import Iterable
from itertools import islice

from stream_processor.models import OrderItem, OrderSummary


def find_most_expensive_item(items: Iterable[OrderItem]) -> OrderItem | None:
    return max(items, key=lambda item: item.price, default=None)


def streaming_average_order_amount(orders: Iterable[OrderSummary]) -> float:
    total = 0.0
    count = 0
    for order in orders:
        total += order.total_amount
        count += 1
    return total / count if count else 0.0


def take_first_orders_matching(
    orders: Iterable[OrderSummary],
    min_amount: float,
    limit: int,
) -> list[OrderSummary]:
    matching = (order for order in orders if order.total_amount >= min_amount)
    return list(islice(matching, limit))