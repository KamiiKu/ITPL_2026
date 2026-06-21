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

def specific_exceptions() -> None:
    try:
        df = pd.read_csv('sales/data/non_existent_file.csv')
    except FileNotFoundError as e:
        print(f"File not found: '{e.filename}'")

    bad_price = "not_a_number"
    try:
        price = float(bad_price)
    except ValueError as e:
        print(f"Cannot convert '{bad_price}' to float.")

    print("C) ZeroDivisionError:")
    units = 0
    try:
        avg = 5000 / units
    except ZeroDivisionError:
        print(f"Cannot compute average - units sold = {units}.")

specific_exceptions()

def multiple_exceptions() -> None:
    def load_column_total(filepath: str, column: str) -> float | None:
        try:
            df = pd.read_csv(filepath)
            return float(df[column].sum())
        except FileNotFoundError:
            print(f"File '{filepath}' does not exist.")
        except KeyError:
            print(f"Column '{column}' not found in CSV.")
        except (TypeError, ValueError) as e:
            print(f"Data type problem: {e}")
        return None
    
    print("Test 1: wrong file path:")
    load_column_total('sales/data/ghost.csv', 'Units')

    print("Test 2: wrong column name:")
    load_column_total(DATA_FILE, 'NonExistentColumn')

    print("Test 3: valid file and column:")
    result = load_column_total(DATA_FILE, 'Units')
    if result is not None:
        print(f"Total Units sold: {result:.0f}")

multiple_exceptions()

def else_clause() -> None:
    def load_and_summarise(filepath: str) -> None:
        try:
            df = pd.read_csv(filepath)
        except FileNotFoundError:
            print(f"Could not find file: {filepath}")
        else:
            df['Revenue'] = df['Units'] * df['Price']
            total = df['Revenue'].sum()
            print(f"{len(df)} rows loaded. Total Revenue: ${total:,.0f}")

    print("Missing file (else does NOT run):")
    load_and_summarise('sales/data/missing.csv')

    print("Real file (else DOES run):")
    load_and_summarise(DATA_FILE)

else_clause()

def finally_clause() -> None:
    def process_report(filepath: str) -> None:
        print(f"[START] Processing: '{filepath}'")
        df = None
        try:
            df = pd.read_csv(filepath)
            _ = df["NonExistentRevenue"]
        except FileNotFoundError:
            print("[ERROR] File not found.")
        except KeyError as e:
            print(f"[ERROR] Missing column: {e}.")
        finally:
            if df is not None:
                print(f"[FINALLY] {len(df)} rows were loaded - releasing resources.")
            else:
                print("[FINALLY] No data was loaded - cleanup complete.")
            print("[FINALLY] This block ALWAYS runs.\n")

    print("Test 1: file loads but column is missing (finally still runs):")
    process_report(DATA_FILE)

    print("Test 2: file is missing entirely (finally still runs):")
    process_report('sales/data/missing.csv')

finally_clause()

def raising_exceptions() -> None:
    def calculate_revenue(units: int, price: float) -> float:
        if not isinstance(units, int):
            raise TypeError(f"Units must be an int, got {type(units).__name__!r}.")
        if not isinstance(price, (int, float)):
            raise TypeError(
                f"price must be a numeric, got {type(price).__name__!r}.")
        if units < 0:
            raise ValueError("Units cannot be negative.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        return units * price

raising_exceptions()


def custom_exceptions() -> None:
    class SalesDataError(Exception):
        """Base exception for all sales-data problems"""
    class NegativeUnitsError(SalesDataError):
        def __init__(self, units: int, product: str) -> None:
            super().__init__(f"Negative units ({units}) for '{product}'")
            self.units = units
            self.product = product

    class UnknownRegionError(SalesDataError):
        VALID = ["North", "South", "East", "West"]

        def __init__(self, region: str) -> None:
            super().__init__(
                f"Unknown region '{region}'. Valid: {self.VALID}"
            )
            self.region = region

    def validate_sale(product: str, region: str, units: int) -> None:
        if units < 0:
            raise NegativeUnitsError(units, product)
        if region not in UnknownRegionError.VALID:
            raise UnknownRegionError(region)
        
    records = [
        ("Laptop", "North", 5),
        ("Phone", "Mars", 10),
        ("Tablet", "South", -2)
    ]

    for product, region, units in records:
        try:
            validate_sale(product, region, units)
            print(f"OK    -{product} / {region} / units={units}")
        except NegativeUnitsError as e:
            print(f"ERROR - NegativeUnitsError: {e}   (e.units={e.units})")
        except UnknownRegionError as e:
            print(
                f"ERROR - UnknownRegionError: {e}   (e.region={e.region!r})"
            )
        except SalesDataError as e:
            print(f"ERROR - SalesDataError: {e}")

custom_exceptions()