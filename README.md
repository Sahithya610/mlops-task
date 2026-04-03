# MLOps Batch Job - Trading Signal Pipeline

Production-ready MLOps pipeline demonstrating reproducibility, observability, and deployment readiness.

## Features

- Deterministic runs via config + seed
- Comprehensive logging and structured metrics
- Docker-ready for one-command deployment
- Robust error handling and validation

## Local Run Instructions

### Prerequisites

```bash
pip install -r requirements.txt
```

### Run Pipeline

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

## Docker Instructions

### Build Image

```bash
docker build -t mlops-task .
```

### Run Container

```bash
docker run --rm mlops-task
```

The container will:
- Process the data pipeline
- Generate metrics.json and run.log
- Print final metrics to stdout
- Exit with code 0 on success, non-zero on failure

## Configuration

Edit `config.yaml` to customize:

```yaml
seed: 42          # Random seed for reproducibility
window: 5         # Rolling window size
version: "v1.0.0" # Pipeline version
```

## Example Output

### Success Metrics (metrics.json)

```json
{
  "version": "v1.0.0",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.503,
  "latency_ms": 107,
  "seed": 42,
  "status": "success"
}
```

### Error Metrics (on failure)

```json
{
  "version": "v1.0.0",
  "status": "error",
  "error_message": "Column 'close' not found in input file"
}
```

### Sample Log Output (run.log)

```
2026-04-03 11:35:40,989 - INFO - Starting MLOps pipeline
2026-04-03 11:35:40,989 - INFO - Loading config from config.yaml
2026-04-03 11:35:40,992 - INFO - Config loaded: seed=42, window=5, version=v1.0.0
2026-04-03 11:35:40,992 - INFO - Loading data from data.csv
2026-04-03 11:35:41,076 - INFO - Data loaded: 10000 rows
2026-04-03 11:35:41,076 - INFO - Computing rolling mean with window=5
2026-04-03 11:35:41,095 - INFO - Signal generation complete
2026-04-03 11:35:41,099 - INFO - Metrics: rows_processed=10000, signal_rate=0.5030, latency_ms=107
2026-04-03 11:35:41,100 - INFO - Output written to metrics.json
2026-04-03 11:35:41,103 - INFO - Pipeline completed successfully
```

## Pipeline Logic

1. **Load Config**: Parse YAML, validate required fields (seed, window, version)
2. **Set Seed**: Ensure deterministic behavior with numpy.random.seed()
3. **Load Data**: Read CSV, validate file exists, non-empty, contains 'close' column
4. **Rolling Mean**: Compute rolling mean on 'close' using configured window (NaN values preserved for first window-1 rows)
5. **Signal Generation**: Binary signal = 1 if close > rolling_mean, else 0 (vectorized operation)
6. **Metrics**: Compute rows_processed, signal_rate (mean of signal), latency_ms
7. **Output**: Write structured JSON + detailed logs

## Error Handling

The pipeline handles:
- Missing or invalid input files
- Empty datasets
- Missing required columns
- Invalid config structure
- All exceptions logged and reported in metrics.json

## Files

- `run.py` - Main pipeline script
- `config.yaml` - Configuration file
- `data.csv` - Sample OHLCV dataset (10,000 rows)
- `requirements.txt` - Python dependencies
- `Dockerfile` - Container definition
- `metrics.json` - Sample successful output
- `run.log` - Sample log output
