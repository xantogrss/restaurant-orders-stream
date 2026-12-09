import csv
import random
import time
import tracemalloc
from collections.abc import Callable, Iterable, Iterator
from itertools import chain, count, islice, pairwise
from pathlib import Path

from stream_processor.models import OrderItem
from stream_processor.pipeline import build_items_pipeline, build_orders_pipeline


def generate_orders_csv(path: Path, records_count: int, seed: int = 42) -> None:
    rng = random.Random(seed)
    dishes = [
        ("Margherita Pizza", "Pizza", 180.0),
        ("Pepperoni Pizza", "Pizza", 215.0),
        ("Four Cheese Pizza", "Pizza", 230.0),
        ("Caesar Salad", "Salads", 145.0),
        ("Greek Salad", "Salads", 150.0),
        ("Cola Zero", "Drinks", 45.0),
        ("Espresso", "Drinks", 55.0),
        ("Latte", "Drinks", 75.0),
        ("Tiramisu", "Desserts", 120.0),
        ("Cheesecake", "Desserts", 135.0),
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["order_id", "dish", "category", "price", "quantity"])
        for idx in range(1, records_count + 1):
            order_id = (idx - 1) // 3 + 1
            dish, category, base_price = rng.choice(dishes)
            price = round(base_price * rng.uniform(0.9, 1.15), 2)
            quantity = rng.randint(1, 4)
            writer.writerow([order_id, dish, category, price, quantity])


def read_all_orders_eager(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def consume_orders_lazy(path: Path) -> int:
    total_count = 0
    for _ in build_orders_pipeline(path):
        total_count += 1
    return total_count


def measure_call(func: Callable, *args) -> tuple[object, float, int]:
    tracemalloc.start()
    start_time = time.perf_counter()
    result = func(*args)
    elapsed = time.perf_counter() - start_time
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, elapsed, peak_bytes


def measure_time_to_first_item(path: Path, category: str = "Pizza") -> tuple[OrderItem | None, float]:
    start_time = time.perf_counter()
    stream = build_items_pipeline(path, category=category)
    first_item = next(iter(stream), None)
    elapsed = time.perf_counter() - start_time
    return first_item, elapsed


def find_first_item_lazy(items: Iterable[OrderItem], min_line_total: float) -> OrderItem | None:
    for item in items:
        if item.line_total >= min_line_total:
            return item
    return None


def find_first_item_eager(path: Path, min_line_total: float) -> OrderItem | None:
    materialized = list(build_items_pipeline(path))
    matching = [item for item in materialized if item.line_total >= min_line_total]
    return matching[0] if matching else None


def flatten_nested_ids(nested: list) -> Iterator[int]:
    for element in nested:
        if isinstance(element, list):
            yield from flatten_nested_ids(element)
        else:
            yield element


def chain_and_pairwise_demo(path_a: Path, path_b: Path) -> list[float]:
    combined_items = chain(build_items_pipeline(path_a), build_items_pipeline(path_b))
    totals = (item.line_total for item in islice(combined_items, 20))
    return [round(curr - prev, 2) for prev, curr in pairwise(totals)]


def infinite_order_codes_demo(limit: int = 10) -> list[str]:
    codes = (f"ORD-{num:06d}" for num in count(start=1))
    return list(islice(codes, limit))