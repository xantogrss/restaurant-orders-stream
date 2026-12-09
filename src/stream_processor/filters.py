from collections.abc import Iterable, Iterator

from stream_processor.models import OrderItem


def validate_order_items(rows: Iterable[dict[str, str]]) -> Iterator[OrderItem]:
    for row in rows:
        try:
            order_id = int(row["order_id"])
            dish = row["dish"].strip()
            category = row["category"].strip()
            price = float(row["price"])
            quantity = int(row["quantity"])
        except (ValueError, TypeError, KeyError, AttributeError):
            continue

        if order_id <= 0 or not dish or not category:
            continue
        if price <= 0 or quantity <= 0:
            continue

        yield OrderItem(
            order_id=order_id,
            dish=dish,
            category=category,
            price=price,
            quantity=quantity,
        )


def filter_by_category(
    items: Iterable[OrderItem],
    category: str,
) -> Iterator[OrderItem]:
    target = category.strip().lower()
    for item in items:
        if item.category.lower() == target:
            yield item