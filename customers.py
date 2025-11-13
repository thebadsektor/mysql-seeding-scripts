from faker import Faker
import random
from datetime import datetime
import csv

# Initialize faker with Philippine locale
fake = Faker('en_PH')

# Output filename
output_file = "seed-customers.sql"
csv_file = "customers.csv"

# Philippine cities for realism
cities = [
    "Laguna", "Quezon City", "Manila", "Makati", "Taguig", "Cebu City", "Davao City",
    "Iloilo City", "Bacolod", "Baguio City", "Cagayan de Oro", "Antipolo",
    "General Santos", "Pasig", "Pasay", "San Fernando", "Cavite City",
    "Lucena", "Naga City", "Tarlac City", "Olongapo"
]

genders = ["Male", "Female", "Other"]

# Number of records
num_records = 2000
records = []

# Generate fake records
for _ in range(num_records):
    gender = random.choice(genders)
    first_name = fake.first_name_male() if gender == "Male" else fake.first_name_female()
    last_name = fake.last_name()
    contact = f"09{random.randint(100000000, 999999999)}"
    city = random.choice(cities)
    join_date = fake.date_between(start_date='-4y', end_date='today')
    records.append((first_name, last_name, gender, contact, city, join_date))

# Option 1: Write to SQL file
with open(output_file, "w", encoding="utf-8") as f:
    f.write("USE big_sales_db;\n")
    f.write("INSERT INTO customers (firstname, lastname, gender, contact, city, join_date) VALUES\n")

    for i, (fn, ln, g, contact, city, date) in enumerate(records):
        line = f"('{fn}', '{ln}', '{g}', '{contact}', '{city}', '{date}')"
        if i < num_records - 1:
            line += ","
        line += "\n"
        f.write(line)
    f.write(";")
print(f"✅ Generated {num_records} customer records → {output_file}")

# Option 2: Also save to CSV for optional loading
with open(csv_file, "w", newline="", encoding="utf-8") as csvf:
    writer = csv.writer(csvf)
    writer.writerow(["firstname", "lastname", "gender", "contact", "city", "join_date"])
    writer.writerows(records)
print(f"✅ Also saved to {csv_file}")