#AI Usage: Used to understand the excersizes and help
#           break down what I need to do.

# Reflection
# 1. While excel makes it easier to understand visually, python is better
#    for automating repetitive tasks especially for large data.

# 2. A business could use append-mode log when keeping track of something such
#    as orders throughout the day. This is useful as it adds new info to the file without deleting
#    anything.

print("---Exercise 2 - Read and print raw rows---")

import csv
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

print("---Exercise 3 - Skip the header---")

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Header:", header)

    for row in reader:
        print(row)

print("---Exercise 4 - Compute totals---")

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        total = price * quantity
        total_revenue += total

        print(f"{product}: {quantity} units × ${price:.2f} = ${total:.2f}")

print(f"Total revenue: ${total_revenue:.2f}")

print("--- Exercise 5 - Filter and write---")

original_count = 0
written_count = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)

    with open("data/cleaned.csv", "w", newline="") as output_file:
        writer = csv.writer(output_file)

        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            original_count += 1

            product = row[0]
            price = float(row[1])
            quantity = int(row[2])

            total = price * quantity

            if total > 100:
                writer.writerow([product, price, quantity, total])
                written_count += 1

print(f"Rows written: {written_count}")
print(f"Original rows: {original_count}")

print("---Exercise 6 - csv.DictReader---")

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        total_revenue += total

        print(f"{product}: ${total:.2f}")

print(f"Total revenue: ${total_revenue:.2f}")

print("---Exercise 7 - Sales summary by product---")

summary = {}

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity

        if product in summary:
            summary[product] += total
        else:
            summary[product] = total

for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

print("---Exercise 8 - Append mode log---")

from datetime import datetime

total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        total_revenue += total

timestamp = datetime.now()

with open("data/run_log.txt", "a") as log_file:
    log_file.write(
        f"{timestamp} - Total revenue: ${total_revenue:.2f}\n")

print("Log updated!")
