from pathlib import Path

from stream_processor.analytics import (
    find_most_expensive_item,
    streaming_average_order_amount,
    take_first_orders_matching,
)
from stream_processor.batches import batched_stream
from stream_processor.pipeline import build_items_pipeline, build_orders_pipeline


def main() -> None:
    path = Path("data/orders.csv")

    print("=== Orders summary ===")
    orders = list(build_orders_pipeline(path))
    for order in orders:
        print(
            f"Order #{order.order_id}: sum={order.total_amount:.2f}, "
            f"qty={order.items_count}, categories={order.categories}"
        )

    print("\n=== Most expensive item (Pizza) ===")
    priciest_pizza = find_most_expensive_item(build_items_pipeline(path, category="Pizza"))
    print(priciest_pizza)

    print("\n=== Streaming average order amount ===")
    avg_order = streaming_average_order_amount(build_orders_pipeline(path))
    print(f"Average order amount: {avg_order:.2f}")

    print("\n=== First 2 orders with total >= 250.0 ===")
    top_orders = take_first_orders_matching(build_orders_pipeline(path), min_amount=250.0, limit=2)
    for order in top_orders:
        print(order)

    print("\n=== Batches of size 2 ===")
    for idx, batch in enumerate(batched_stream(build_orders_pipeline(path), batch_size=2), start=1):
        print(f"Batch {idx}: {[o.order_id for o in batch]}")


if __name__ == "__main__":
    main()