import csv  # importing data
from typing import List, Dict 

def load_csv_file(file_path: str) -> List[Dict]:
    data = []
    with open(file_path, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

def extract_column(data: List[Dict], column_name: str) -> List[float]:
    return [float(item[column_name]) for item in data]