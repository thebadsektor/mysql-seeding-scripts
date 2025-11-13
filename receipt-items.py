import random
import csv
from faker import Faker

fake = Faker('en_PH')

# Config
RECEIPT_COUNT = 5000
PRODUCT_COUNT = 1300
OUTPUT_SQL = "seed-receipt-items.sql"
OUTPUT_CSV = "receipt_items.csv"

# Range of items per receipt
MIN_ITEMS = 1
MAX_ITEMS = 6

# Generate records
records = []
receipt_item_id = 1

for receipt_id in range(1, RECEIPT_COUNT + 1):
    num_items = random.randint(MIN_ITEMS, MAX_ITEMS)

    for _ in range(num_items):
        product_id = random.randint(1, PRODUCT_COUNT)
        quantity = random.randint(1, 10)
        price_each = round(random.uniform(50.00, 5000.00), 2)  # varies across product categories
        discount = round(random.choice([0, random.uniform(5.00, 50.00)]), 2)  # sometimes has small discounts
        records.append((receipt_item_id, receipt_id, product_id, quantity, price_each, discount))
        receipt_item_id += 1

# Write SQL file
with open(OUTPUT_SQL, "w", encoding="utf-8") as f:
    f.write("USE big_sales_db;\n")
    f.write("INSERT INTO receipt_items (id, receipt_id, product_id, quantity, price_each, discount) VALUES\n")

    for i, rec in enumerate(records):
        rid, receipt_id, product_id, quantity, price_each, discount = rec
        line = f"({rid}, {receipt_id}, {product_id}, {quantity}, {price_each}, {discount})"
        if i < len(records) - 1:
            line += ","
        line += "\n"
        f.write(line)
    f.write(";")

print(f"✅ Generated {len(records)} receipt item records → {OUTPUT_SQL}")

# Optional CSV output
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["id", "receipt_id", "product_id", "quantity", "price_each", "discount"])
    writer.writerows(records)

print(f"✅ Also saved CSV file → {OUTPUT_CSV}")