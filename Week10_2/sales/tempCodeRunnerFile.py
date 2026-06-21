import os
import traceback
from contextlib import suppress, contextmanager
import pandas as pd

DATA_FILE = 'sales/data/sales.csv'

def basic_try_except():
    try:
        df = pd.read_csv('data/sales.csv')
    except Exception as e:
        print("An error occurred, but we handle it, program keeps running.")

    try:
        df = pd.read_csv(DATA_FILE)
        print(f"Loaded {len(df)} rows successfully.")
    except Exception:
        print("Failed to load the sales data file.")

basic_try_except()