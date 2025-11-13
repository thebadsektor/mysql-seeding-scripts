from faker import Faker
import random
import csv
from datetime import datetime

fake = Faker('en_PH')

# Configuration
NUM_RECORDS = 1300
OUTPUT_SQL = "seed-products.sql"
OUTPUT_CSV = "products.csv"

categories = {
    "Electronics": {
        "brands": ["Samsung", "Sony", "JBL", "Anker", "Logitech", "Xiaomi", "Apple", "Belkin"],
        "templates": ["Wireless Earbuds", "Bluetooth Speaker", "Smartwatch", "HDMI Cable", "Powerbank", "USB Flash Drive", "Phone Charger", "LED Monitor"],
        "price_range": (250, 25000)
    },
    "Office": {
        "brands": ["Faber-Castell", "Pilot", "Deli", "Double A", "Mongol", "Canon", "Brother"],
        "templates": ["Ballpen Pack", "Bond Paper Ream", "Ink Cartridge", "Whiteboard Marker", "Stapler", "Office Chair", "Paper Shredder"],
        "price_range": (50, 5000)
    },
    "Grocery": {
        "brands": ["Nestle", "Century", "Minola", "Del Monte", "Lucky Me", "Wilkins", "UFC", "Ajinomoto"],
        "templates": ["Instant Noodles", "Canned Goods", "Cooking Oil", "Sugar Pack", "Bottled Water", "Coffee Sachet", "Snack Pack", "Rice 5kg"],
        "price_range": (10, 800)
    },
    "Clothing": {
        "brands": ["Bench", "Penshoppe", "Nike", "Adidas", "Levis", "Uniqlo", "H&M"],
        "templates": ["T-Shirt", "Jeans", "Hoodie", "Jacket", "Cap", "Shorts", "Socks", "Shoes"],
        "price_range": (150, 6000)
    },
    "Accessories": {
        "brands": ["Casio", "Ray-Ban", "Fossil", "Jansport", "Guess", "Oakley"],
        "templates": ["Wrist Watch", "Sunglasses", "Wallet", "Backpack", "Keychain", "Belt", "Bag", "Necklace"],
        "price_range": (250, 8000)
    },
    "Hardware": {
        "brands": ["Stanley", "Makita", "Bosch", "Black & Decker", "Tajima", "Ingco"],
        "templates": ["Screwdriver Set", "Hammer", "Wrench", "Measuring Tape", "Power Drill", "Pliers", "Saw Blade"],
        "price_range": (100, 15000)
    }
}

# Generate records
records = []
for _ in range(NUM_RECORDS):
    category = random.choice(list(categories.keys()))
    info = categories[category]

    brand = random.choice(info["brands"])
    product = random.choice(info["templates"])
    name = f"{brand} {product}"

    price = round(random.uniform(*info["price_range"]), 2)
    stock = random.randint(10, 500)
    supplier_id = random.randint(1, 23)
    created_at = fake.date_time_between(start_date="-2y", end_date="now")

    records.append((name, category, brand, supplier_id, price, stock, created_at))

# Write SQL file
with open(OUTPUT_SQL, "w", encoding="utf-8") as f:
    f.write("USE big_sales_db;\n")
    f.write("INSERT INTO products (name, category, brand, supplier_id, price, stock, created_at) VALUES\n")

    for i, rec in enumerate(records):
        name, category, brand, supplier_id, price, stock, created_at = rec
        line = f"('{name}', '{category}', '{brand}', {supplier_id}, {price}, {stock}, '{created_at}')"
        if i < NUM_RECORDS - 1:
            line += ","
        line += "\n"
        f.write(line)
    f.write(";")

print(f"✅ Generated {NUM_RECORDS} SQL insert records → {OUTPUT_SQL}")

# Write CSV (optional)
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["name", "category", "brand", "supplier_id", "price", "stock", "created_at"])
    writer.writerows(records)

print(f"✅ Also saved CSV file → {OUTPUT_CSV}")