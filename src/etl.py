# src/etl.py
import pandas as pd
from pathlib import Path
from src.config import RAW_DIR, PROCESSED_DIR, DEFAULT_RAW_CSV
import numpy as np

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def load_raw(path: Path = DEFAULT_RAW_CSV, nrows=None):
    df = pd.read_csv(path, nrows=nrows)
    return df

def basic_clean(df: pd.DataFrame) -> pd.DataFrame:
    # typical cleaning steps — adapt column names to your CSV
    df = df.copy()
    # Ensure timestamps
    for col in ["pickup_datetime", "dropoff_datetime"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # drop rows with missing critical fields
    required = []
    for c in ["pickup_datetime", "dropoff_datetime", "trip_distance"]:
        if c in df.columns:
            required.append(c)
    if required:
        df = df.dropna(subset=required)

    # remove zero or negative distances or durations
    if "trip_distance" in df.columns:
        df = df[df["trip_distance"] > 0]
    if "pickup_datetime" in df.columns and "dropoff_datetime" in df.columns:
        df["duration_sec"] = (df["dropoff_datetime"] - df["pickup_datetime"]).dt.total_seconds()
        df = df[df["duration_sec"] > 0]

    # numeric cast
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    for c in numeric_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce')
    return df

def save_processed(df: pd.DataFrame, filename="trips_processed.csv"):
    out = PROCESSED_DIR / filename
    df.to_csv(out, index=False)
    return out

def run_etl(raw_path: Path = DEFAULT_RAW_CSV, nrows=None):
    print("Loading raw data...")
    df = load_raw(raw_path, nrows=nrows)
    print("Cleaning...")
    df2 = basic_clean(df)
    print(f"Saving processed data to {PROCESSED_DIR}")
    save_processed(df2)
    return df2

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--raw", default=str(DEFAULT_RAW_CSV))
    p.add_argument("--nrows", type=int, default=None)
    args = p.parse_args()
    run_etl(Path(args.raw), args.nrows)
