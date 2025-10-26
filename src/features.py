# src/features.py
import pandas as pd
import numpy as np
from pathlib import Path
from src.config import PROCESSED_DIR

def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "pickup_datetime" in df.columns:
        dt = pd.to_datetime(df["pickup_datetime"], errors="coerce")
        df["pickup_hour"] = dt.dt.hour
        df["pickup_weekday"] = dt.dt.weekday
        df["pickup_month"] = dt.dt.month
    return df

def add_speed_feature(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # expect distance in miles (or km) and duration_sec
    if "trip_distance" in df.columns and "duration_sec" in df.columns:
        # protect division by zero
        df["speed_m_s"] = df["trip_distance"] / df["duration_sec"]
        df["speed_m_s"].replace([np.inf, -np.inf], np.nan, inplace=True)
    return df

def build_features(processed_csv: Path = PROCESSED_DIR / "trips_processed.csv"):
    df = pd.read_csv(processed_csv, parse_dates=["pickup_datetime"], low_memory=False)
    df = add_time_features(df)
    df = add_speed_feature(df)
    # drop rows with NaNs in critical engineered features
    df = df.dropna(subset=["duration_sec", "trip_distance", "speed_m_s"])
    out = processed_csv.parent / "trips_features.csv"
    df.to_csv(out, index=False)
    return out

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--processed", default=str(PROCESSED_DIR / "trips_processed.csv"))
    args = parser.parse_args()
    print("Building features...")
    print(build_features(Path(args.processed)))
