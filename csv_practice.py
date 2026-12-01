
# Reflection 1:
# Python makes ETL easier because it can automatically read, clean, calculate,
# and save large amounts of data using repeatable code. Excel is easier for
# manually inspecting data, making quick changes, and creating visual charts.

# Reflection 2:
# A business could use an append-mode log to track daily sales totals.
# Append mode is useful because it preserves previous records while adding
# new entries, allowing the business to review its sales history over time.

import csv
import os
from datetime import datetime

# Exercise 1: Check the CSV file
print("EXERCISE 1")

if os.path.exists("data/sales.csv"):
    print("Sales file exists!")

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)
    rows = list(reader)

print("Header:", header)
print("Number of data rows:", len(rows))


# Exercise 2: Read and print every row
print("\nEXERCISE 2")

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)


# Exercise 3: Separate the header
print("\nEXERCISE 3")

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Header:", header)

    for row in reader:
        print(row)


# Exercise 4: Calculate revenue
print("\nEXERCISE 4")

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        revenue = price * quantity
        total_revenue += revenue

        print(f"{product}: {quantity} units × ${price:.2f} = ${revenue:.2f}")

print(f"Total revenue: ${total_revenue:.2f}")


# Exercise 5: Write a cleaned CSV
print("\nEXERCISE 5")

qualifying_rows = 0

with open("data/sales.csv", "r") as infile:
    reader = csv.reader(infile)
    header = next(reader)

    with open("data/cleaned.csv", "w", newline="") as outfile:
        writer = csv.writer(outfile)

        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            product = row[0]
            price = float(row[1])
            quantity = int(row[2])

            total = price * quantity

            if total > 100:
                writer.writerow([product, price, quantity, f"{total:.2f}"])
                qualifying_rows += 1

print("Qualifying orders:", qualifying_rows)
print("Original orders:", len(rows))


# Exercise 6: Read using DictReader
print("\nEXERCISE 6")

dict_total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        revenue = price * quantity
        dict_total_revenue += revenue

print(f"DictReader total revenue: ${dict_total_revenue:.2f}")

# csv.reader accesses values by their column positions.
# DictReader accesses values by their column names, making code easier to read.


# Exercise 7: Summarize revenue by product
print("\nEXERCISE 7")

product_totals = {}

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        revenue = price * quantity

        if product in product_totals:
            product_totals[product] += revenue
        else:
            product_totals[product] = revenue

for product in sorted(product_totals):
    print(f"{product}: ${product_totals[product]:.2f}")


# Exercise 8: Append to the run log
print("\nEXERCISE 8")

current_time = datetime.now()

with open("data/run_log.txt", "a") as file:
    file.write(
        f"{current_time} - Total revenue: ${total_revenue:.2f}\n"
    )

print("Total revenue:", f"${total_revenue:.2f}")
print("Run log updated!")
