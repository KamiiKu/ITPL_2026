import datetime
import functools

SALES_RECORDS = [
    {"date": "2023-01-05", "product": "Laptop", "region": "North", "units": 3, "price": 999},
    {"date": "2023-01-08", "product": "Phone", "region": "South", "units": 10, "price": 499},
    {"date": "2023-01-12", "product": "Tablet", "region": "East", "units": 5, "price": 329},
    {"date": "2023-01-15", "product": "Monitor", "region": "West", "units": 7, "price": 249},
    {"date": "2023-02-03", "product": "Laptop", "region": "East", "units": 4, "price": 999},
    {"date": "2023-02-07", "product": "Phone", "region": "North", "units": 12, "price": 499},
    {"date": "2023-03-08", "product": "Phone", "region": "North", "units": 14, "price": 499},
    {"date": "2023-03-12", "product": "Tablet", "region": "West", "units": 9, "price": 329}
]
def announce(func):
    def wrapper():
        print("-" * 40)
        print(f" Report: {func.__name__}")
        print(f" Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("-" * 40)
        func()
        print("-" * 40)
    return wrapper

@announce
def sales_summary():
    total = sum(r["units"] * r["price"] for r in SALES_RECORDS)
    print(f" Total Revenue: ${total:,.2f}")

sales_summary()


def announce_with_args(func):

    def wrapper(*args, **kwargs):
        print(f"[START] Calling '{func.__name__}' ...")
        result = func(*args, **kwargs)
        print(f"[END]  '{func.__name__}' finished.")
        return result
    return wrapper

@announce_with_args
def total_revenue_by_product(product):
    total = sum(
        r["units"] * r["price"]
        for r in SALES_RECORDS
        if r["product"] == product
    )
    print(f" Revenue for '{product}': ${total:,.2f}")
    return total

@announce_with_args
def units_sold(product, region):
    units = sum(
        ["units"]
        for r in SALES_RECORDS
        if r ["product"] == product and r["region"] == region
    )
    print(f" Units of '{product}' in '{region}': {units}")
    return units

total_revenue_by_product("Laptop")
units_sold("Phone", "North")


def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def good_decorator(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@bad_decorator
def report_without_wraps():

    return len(SALES_RECORDS)

@good_decorator
def report_with_wraps():

    return len(SALES_RECORDS)


def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for i in range(1, times + 1):
                print(f" Run{i}/{times}:")
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def print_top_product():
    top = max(SALES_RECORDS)