import csv
import itertools
import os
import random
from datetime import date, timedelta

SAMPLE_SALES = [
    {"date": "2023-01-05", "product": "Laptop", "region": "North", "units": 3, "price": 999},
    {"date": "2023-01-08", "product": "Phone", "region": "South", "units": 10, "price": 499},
    {"date": "2023-01-12", "product": "Tablet", "region": "East", "units": 5, "price": 329},
    {"date": "2023-01-15", "product": "Monitor", "region": "West", "units": 7, "price": 249},
    {"date": "2023-02-03", "product": "Laptop", "region": "East", "units": 4, "price": 999},
    {"date": "2023-02-07", "product": "Phone", "region": "North", "units": 12, "price": 499},
    {"date": "2023-03-08", "product": "Phone", "region": "North", "units": 14, "price": 499},
    {"date": "2023-03-12", "product": "Tablet", "region": "West", "units": 9, "price": 329}
]

def get_all_revenues_list(sales_data):
    revenues = []
    for row in sales_data:
        revenues.append(row["units"] * row["price"])
    return revenues

get_all_revenues_list(SAMPLE_SALES)

def revenue_generator(sales_data):
    for row in sales_data:
        yield row["units"] * rows["price"]

gen = revenue_generator(SAMPLE_SALES)
print("\nGenerator function -> {type(gen)}")
print(" (No revenues computed yet, the function body hasn't run at all!)")


print("\nPulling values one at a time with next():")
print(f" next() call 1 -> ${next(gen):,}")
print(f" next() call 2 -> ${next(gen):,}")

print("\nConsuming the rest with a for-loop:")
for rev in gen:
    print(f" ${rev:,}")


for i in range(5):
    print(i)

for i in range(3, 8):
    print(i)

for i in range(1, 10, 2):
    print(i)


def range_with_step(start, stop, step=1):
    current = start
    while current < stop:
        yield current
        current += step

print("Sale IDs 1-4 (step=1):", list(range_with_step(1, 5)))

print("Sale IDs 1-4 (step=2):", list(range_with_step(1, 10, 2)))

print("Every 3rd week of a quarter:", list(range_with_step(1, 14, 3)))

print("Every 5th record index in our dataset:", list(range_with_step(0, 25, 5)))

print("\nLazy: generating sale IDs but stopping after the 3rd:")
id_gen = range_with_step(1001, 9999)
for _ in range(3):
    print(f" Sale #{next(id_gen)}")

laptop_rev_list = [r["units"] * r["price"]
                    for r in SAMPLE_SALES if r["product"] == "Laptop"]
print(
    f"List comprehension -> {type(laptop_rev_list).__name__}: {laptop_rev_list}"
)

laptop_rev_gen = (r["units"] * r["price"]
                   for r in SAMPLE_SALES if r["product"] == "Laptop")
print(f"Generator expression -> {type(laptop_rev_gen)}")

print(f"Total Laptop revenue: ${sum(laptop_rev_gen):,}")

total = sum(r["units"] * r["price"] for r in SAMPLE_SALES  if r["region"] == "North")
print(f"Total revenue (all products): ${total:,}")

north_products = list(r["product"]
                      for r in SAMPLE_SALES if r["region"] == "North")
print(f"Products sold in North: {north_products}")
