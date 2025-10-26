# src/config.py
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
MODELS_DIR = DATA_DIR / "models"

# dataset-specific
DEFAULT_RAW_CSV = RAW_DIR / "trips_sample.csv"

# model hyperparams
MODEL_PARAMS = {
    "n_estimators": 100,
    "contamination": 0.01,
    "random_state": 42
}
