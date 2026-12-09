from collections.abc import Iterable, Iterator
from itertools import groupby

from stream_processor.models import OrderItem, OrderSummary


def normalize_order_items(items: Iterable[OrderItem]) -> Iterator[OrderItem]:
    for item in items:
        yield item._replace(
            dish=item.dish.strip().title(),
            category=item.category.strip().title(),
        )


def group_orders_by_id(items: Iterable[OrderItem]) -> Iterator[OrderSummary]:
    sorted_items = sorted(items, key=lambda x: x.order_id)
    for order_id, group in groupby(sorted_items, key=lambda x: x.order_id):
        group_list = list(group)
        total_amount = sum(entry.price * entry.quantity for entry in group_list)
        items_count = sum(entry.quantity for entry in group_list)
        categories = tuple(sorted({entry.category for entry in group_list}))
        yield OrderSummary(
            order_id=order_id,
            total_amount=total_amount,
            items_count=items_count,
            categories=categories,
        )