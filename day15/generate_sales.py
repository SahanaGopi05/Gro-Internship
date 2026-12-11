
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = ["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse"]
regions = ["Chennai", "Bangalore", "Mumbai", "Delhi", "Hyderabad"]

sales = []

start_date = datetime(2026, 1, 1)

for i in range(250):
    sales.append({
        "date": start_date + timedelta(days=random.randint(0, 180)),
        "product": random.choice(products),
        "region": random.choice(regions),
        "units": random.choice([random.randint(1, 30), None]),
        "price": random.choice([random.randint(100, 50000), None])
    })

df = pd.DataFrame(sales)

df.to_csv("sales.csv", index=False)

print("Sales CSV created successfully!")
print("Total rows:", len(df))
