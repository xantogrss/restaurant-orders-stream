# Streaming Restaurant Order Processing (Variant 11)

Laboratory Work No. 3: Iterators, generators, `itertools`, and lazy data stream processing in Python.

## Input Format
`order_id,dish,category,price,quantity`

## Project Structure
- `src/stream_processor/` — stream pipeline modules (`readers.py`, `parsers.py`, `filters.py`, `transformations.py`, `batches.py`, `analytics.py`, `pipeline.py`, `main.py`, `benchmark.py`, `run_experiments.py`)
- `data/orders.csv` — sample dataset with valid and invalid records
- `data/bench/results.txt` — benchmark output for eager vs. lazy execution and early termination

## Run
```powershell
$env:PYTHONPATH = "src"
python -m stream_processor.main
python -m stream_processor.run_experiments > data\bench\results.txt