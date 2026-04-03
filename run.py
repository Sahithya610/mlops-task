#!/usr/bin/env python3
"""
MLOps Data Processing Pipeline
Reads CSV, computes rolling mean, generates binary signal, outputs metrics.
"""

import argparse
import json
import logging
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml


def setup_logging(log_file):
    """Configure logging with timestamp format."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )


def load_config(config_path):
    """Load and validate YAML configuration."""
    logging.info(f"Loading config from {config_path}")

    if not Path(config_path).exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    # Validate required fields
    required_fields = ['seed', 'window', 'version']
    for field in required_fields:
        if field not in config:
            raise ValueError(f"Missing required config field: {field}")

    logging.info(
        f"Config loaded: seed={config['seed']}, window={config['window']}, version={config['version']}"
    )
    return config


def load_data(input_path):
    """Load and validate CSV data."""
    logging.info(f"Loading data from {input_path}")

    if not Path(input_path).exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    try:
        df = pd.read_csv(input_path)
    except Exception:
        raise ValueError("Invalid CSV format")

    if df.empty:
        raise ValueError("Input file is empty")

    if 'close' not in df.columns:
        raise ValueError("Column 'close' not found in input file")

    logging.info(f"Data loaded: {len(df)} rows")
    return df


def process_data(df, window):
    """Compute rolling mean and generate binary signal."""
    logging.info(f"Computing rolling mean with window={window}")

    # Compute rolling mean (keep NaN values)
    df['rolling_mean'] = df['close'].rolling(window=window).mean()

    # Generate binary signal (vectorized)
    df['signal'] = (df['close'] > df['rolling_mean']).astype(int)

    logging.info("Signal generation complete")
    return df


def compute_metrics(df):
    """Compute pipeline metrics."""
    rows_processed = len(df)
    signal_rate = df['signal'].mean()

    return rows_processed, signal_rate


def write_output(output_path, data):
    """Write JSON output to file and stdout."""
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=2)

    print(json.dumps(data, indent=2))
    logging.info(f"Output written to {output_path}")


def main():
    """Main pipeline execution."""
    parser = argparse.ArgumentParser(description='MLOps Data Processing Pipeline')
    parser.add_argument('--input', required=True, help='Path to input CSV file')
    parser.add_argument('--config', required=True, help='Path to YAML config file')
    parser.add_argument('--output', required=True, help='Path to output JSON file')
    parser.add_argument('--log-file', required=True, help='Path to log file')

    args = parser.parse_args()

    setup_logging(args.log_file)

    logging.info("Starting MLOps pipeline")
    logging.info(f"Arguments: input={args.input}, config={args.config}, output={args.output}")

    start_time = time.time()
    config = None

    try:
        # Load configuration
        config = load_config(args.config)

        # Set random seed
        np.random.seed(config['seed'])

        # Load data
        df = load_data(args.input)

        # Process data
        df = process_data(df, config['window'])

        # Compute metrics
        rows_processed, signal_rate = compute_metrics(df)

        # Compute latency AFTER everything
        latency_ms = int((time.time() - start_time) * 1000)

        logging.info(f"Metrics: rows_processed={rows_processed}, signal_rate={signal_rate:.4f}, latency_ms={latency_ms}")

        # Success output
        output_data = {
            "version": config["version"],
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": float(signal_rate),
            "latency_ms": latency_ms,
            "seed": config["seed"],
            "status": "success"
        }

        write_output(args.output, output_data)

        logging.info("Pipeline completed successfully")
        sys.exit(0)

    except Exception as e:
        logging.error(f"Pipeline failed: {str(e)}")

        error_data = {
            "version": config["version"] if config and "version" in config else "v1",
            "status": "error",
            "error_message": str(e)
        }

        write_output(args.output, error_data)

        sys.exit(1)


if __name__ == "__main__":
    main()