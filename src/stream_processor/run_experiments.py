from pathlib import Path

from stream_processor.benchmark import (
    chain_and_pairwise_demo,
    consume_orders_lazy,
    find_first_item_eager,
    find_first_item_lazy,
    flatten_nested_ids,
    generate_orders_csv,
    infinite_order_codes_demo,
    measure_call,
    measure_time_to_first_item,
    read_all_orders_eager,
)
from stream_processor.pipeline import build_items_pipeline


def run_all() -> None:
    sizes = [10_000, 100_000, 500_000]
    data_dir = Path("data/bench")

    print("Records | Eager time (s) | Lazy time (s) | Eager peak (MB) | Lazy peak (MB) | TTFR lazy (s)")
    print("-" * 98)

    for size in sizes:
        csv_path = data_dir / f"orders_{size}.csv"
        generate_orders_csv(csv_path, size)

        eager_rows, eager_time, eager_peak = measure_call(read_all_orders_eager, csv_path)
        _ = len(eager_rows)
        lazy_orders, lazy_time, lazy_peak = measure_call(consume_orders_lazy, csv_path)
        _ = lazy_orders
        _, ttfr = measure_time_to_first_item(csv_path, category="Desserts")

        print(
            f"{size:>7} | {eager_time:>14.4f} | {lazy_time:>13.4f} | "
            f"{eager_peak / (1024 * 1024):>15.3f} | {lazy_peak / (1024 * 1024):>14.3f} | {ttfr:>13.6f}"
        )

    large_path = data_dir / "orders_1000000.csv"
    generate_orders_csv(large_path, 1_000_000)

    _, lazy_early_time, lazy_early_peak = measure_call(
        find_first_item_lazy,
        build_items_pipeline(large_path),
        700.0,
    )
    _, eager_early_time, eager_early_peak = measure_call(
        find_first_item_eager,
        large_path,
        700.0,
    )

    print("\n=== Early termination on 1,000,000 records (line_total >= 700.0) ===")
    print(f"Lazy  : time={lazy_early_time:.4f}s, peak={lazy_early_peak / (1024 * 1024):.3f} MB")
    print(f"Eager : time={eager_early_time:.4f}s, peak={eager_early_peak / (1024 * 1024):.3f} MB")

    print("\n=== Bonus checks ===")
    print("Infinite + islice:", infinite_order_codes_demo(5))
    print("Recursive yield from:", list(flatten_nested_ids([101, [102, [103, 104]], 105])))
    diffs = chain_and_pairwise_demo(data_dir / "orders_10000.csv", data_dir / "orders_10000.csv")
    print("Chain + pairwise (first 5 diffs):", diffs[:5])


if __name__ == "__main__":
    run_all()