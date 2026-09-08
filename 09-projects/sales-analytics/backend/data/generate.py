import csv
import random
import os
from datetime import date, timedelta
from typing import List, Dict


PRODUCTS = {
    "Electronics": ["Smartphone X", "Laptop Pro", "Wireless Earbuds", "Tablet Air", "Smart Watch", "Bluetooth Speaker", "USB Hub", "Monitor 27"],
    "Clothing": ["Denim Jacket", "Cotton T-Shirt", "Running Shoes", "Wool Sweater", "Casual Sneakers", "Leather Belt", "Summer Dress", "Winter Coat"],
    "Home & Garden": ["Indoor Plant Pot", "LED Desk Lamp", "Throw Pillow Set", "Kitchen Knife Set", "Wall Art Frame", "Bamboo Shelf", "Coffee Maker", "Vacuum Cleaner"],
    "Books": ["Python Programming", "Data Science 101", "AI Revolution", "Business Strategy", "Creative Writing", "World History", "Cookbook Deluxe", "Mindfulness Guide"],
    "Sports": ["Yoga Mat", "Dumbbell Set", "Resistance Bands", "Jump Rope", "Water Bottle", "Fitness Tracker", "Tennis Racket", "Cycling Helmet"],
    "Food & Beverages": ["Organic Coffee Beans", "Green Tea Pack", "Protein Bars", "Almond Butter", "Dark Chocolate", "Mixed Nuts", "Kombucha Pack", "Spice Set"],
}

REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East", "Africa"]
SEGMENTS = ["Consumer", "Business", "Enterprise", "SMB"]
BASE_PRICES = {
    "Electronics": (50, 2000),
    "Clothing": (15, 250),
    "Home & Garden": (10, 300),
    "Books": (10, 80),
    "Sports": (8, 150),
    "Food & Beverages": (5, 60),
}


def generate_sales_data(
    start_date: date = date(2024, 1, 1),
    end_date: date = date(2025, 12, 31),
    records_per_day: int = 50,
    output_path: str = None,
) -> List[Dict]:
    records = []
    current = start_date
    record_id = 1

    while current <= end_date:
        day_multiplier = 1.0
        if current.weekday() >= 5:
            day_multiplier = 0.7 + random.random() * 0.3
        if current.month == 12 and current.day >= 15:
            day_multiplier *= 1.5 + random.random() * 0.5
        if current.month == 11 and current.day >= 25:
            day_multiplier *= 1.3 + random.random() * 0.4

        daily_records = max(1, int(records_per_day * day_multiplier))

        for _ in range(daily_records):
            category = random.choice(list(PRODUCTS.keys()))
            product = random.choice(PRODUCTS[category])
            min_price, max_price = BASE_PRICES[category]
            unit_price = round(random.uniform(min_price, max_price), 2)
            quantity = random.randint(1, 20)
            total = round(unit_price * quantity, 2)

            records.append({
                "id": record_id,
                "date": current.isoformat(),
                "product": product,
                "category": category,
                "quantity": quantity,
                "unit_price": unit_price,
                "total_sales": total,
                "region": random.choice(REGIONS),
                "customer_segment": random.choice(SEGMENTS),
            })
            record_id += 1

        current += timedelta(days=1)

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)

    return records


if __name__ == "__main__":
    path = os.path.join(os.path.dirname(__file__), "sales_2024_2025.csv")
    data = generate_sales_data(output_path=path)
    print(f"Generated {len(data)} sales records -> {path}")
