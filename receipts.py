from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('en_PH')

# Configuration
NUM_RECORDS = 5000  # You can change this to any number
OUTPUT_SQL = "seed-receipts.sql"
OUTPUT_CSV = "receipts.csv"

# Payment methods to randomize
payment_methods = ['Cash', 'Card', 'Online', 'GCash', 'Other']

# Generate random date within a recent range
def random_date(start_year=2022, end_year=2025):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)

# Generate records
records = []
for _ in range(NUM_RECORDS):
    customer_id = random.randint(1, 2000)
    branch_id = random.randint(1, 7)
    sale_date = random_date()
    payment_method = random.choice(payment_methods)
    total_amount = round(random.uniform(150.00, 20000.00), 2)  # realistic sales range
    records.append((customer_id, sale_date, branch_id, payment_method, total_amount))

# Write SQL file
with open(OUTPUT_SQL, "w", encoding="utf-8") as f:
    f.write("USE big_sales_db;\n")
    f.write("INSERT INTO receipts (customer_id, sale_date, branch_id, payment_method, total_amount) VALUES\n")

    for i, rec in enumerate(records):
        customer_id, sale_date, branch_id, payment_method, total_amount = rec
        f.write(f"({customer_id}, '{sale_date}', {branch_id}, '{payment_method}', {total_amount})")
        if i < NUM_RECORDS - 1:
            f.write(",\n")
        else:
            f.write(";\n")

print(f"✅ Generated {NUM_RECORDS} receipt records → {OUTPUT_SQL}")

# Optional CSV output
import csv
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as csvf:
    writer = csv.writer(csvf)
    writer.writerow(["customer_id", "sale_date", "branch_id", "payment_method", "total_amount"])
    writer.writerows(records)
print(f"✅ Also saved CSV file → {OUTPUT_CSV}")