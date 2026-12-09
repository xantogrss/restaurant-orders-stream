from collections.abc import Iterator
from pathlib import Path

from stream_processor.filters import filter_by_category, validate_order_items
from stream_processor.models import OrderItem, OrderSummary
from stream_processor.parsers import parse_csv_rows
from stream_processor.readers import read_lines
from stream_processor.transformations import group_orders_by_id, normalize_order_items


def build_items_pipeline(
    path: Path,
    category: str | None = None,
) -> Iterator[OrderItem]:
    lines = read_lines(path)
    rows = parse_csv_rows(lines)
    valid_items = validate_order_items(rows)
    normalized_items = normalize_order_items(valid_items)
    if category:
        return filter_by_category(normalized_items, category)
    return normalized_items


def build_orders_pipeline(
    path: Path,
    category: str | None = None,
) -> Iterator[OrderSummary]:
    items = build_items_pipeline(path, category=category)
    return group_orders_by_id(items)