import os 
import random 
from datetime import datetime, timedelta
import pandas as pd
from faker import Faker


Faker.seed(42)
random.seed(42)
fake = Faker()

OUTPUT_DIR = "data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

NUM_CUSTOMERS = 500
NUM_PRODUCTS= 50
NUM_ORDERS = 2000

def generate_customers(n: int) -> pd.DataFrame:
    customers = []
    for i in range(1 , n+1):
        customers.append({
            "customer_id": i,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email().upper() if i % 10 == 0 else fake.email(),
            "country":fake.country(),
            "created_at": fake.date_time_between(start_date="-2y", end_date="-1y").isoformat(),
        })
    return pd.DataFrame(customers)


def generate_products(n: int)-> pd.DataFrame:
    categories = ["Electronics", "Clothing", "Home & Kitchen", "Books", "Sports"]
    products= []
    for i in range (1, n+1):
        products.append({
            "product_id": i,
            "product_name": f"{fake.word().capitalize()} {fake.word().capitalize()}",
            "category": random.choice(categories),
            "price": round(random.uniform(10.0, 500.0), 2),
        })
    return pd.DataFrame(products)


def generate_orders(n: int, customer_ids: list[int]) -> pd.DataFrame:
    statuses = ["completed", "completed", "completed", "cancelled", "returned"]
    orders = []
    for i in range(1, n + 1):
        orders.append({
            "order_id": i,
            "customer_id": random.choice(customer_ids),
            "order_date": fake.date_time_between(start_date="-1y", end_date="now").isoformat(),
            "status": random.choice(statuses),
        })
    return pd.DataFrame(orders)


def generate_order_items(orders_df: pd.DataFrame, products_df: pd.DataFrame) -> pd.DataFrame:
    items = []
    item_id = 1
    product_prices = products_df.set_index("product_id")["price"].to_dict()
    product_ids = list(product_prices.keys())

    for order_id in orders_df["order_id"]:
        num_items = random.randint(1, 4)
        chosen_products = random.sample(product_ids, num_items)
        for pid in chosen_products:
            items.append({
                "order_item_id": item_id,
                "order_id": order_id,
                "product_id": pid,
                "quantity": random.randint(1, 3),
                "unit_price": product_prices[pid],
            })
            item_id += 1
    return pd.DataFrame(items)


if __name__ == "__main__":
    print("Generating datasets...")
    customers_df = generate_customers(NUM_CUSTOMERS)
    products_df = generate_products(NUM_PRODUCTS)
    orders_df = generate_orders(NUM_ORDERS, customers_df["customer_id"].tolist())
    order_items_df = generate_order_items(orders_df, products_df)

    customers_df.to_csv(f"{OUTPUT_DIR}/customers.csv", index=False)
    products_df.to_csv(f"{OUTPUT_DIR}/products.csv", index=False)
    orders_df.to_csv(f"{OUTPUT_DIR}/orders.csv", index=False)
    order_items_df.to_csv(f"{OUTPUT_DIR}/order_items.csv", index=False)

    print(f"Done! Generated:")
    print(f"  - customers.csv ({len(customers_df)} rows)")
    print(f"  - products.csv ({len(products_df)} rows)")
    print(f"  - orders.csv ({len(orders_df)} rows)")
    print(f"  - order_items.csv ({len(order_items_df)} rows)")

