# ecom_sales_analysis.py
import random
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------
# 1) Generate synthetic dataset
# -----------------------
random.seed(42)
np.random.seed(42)

n_orders = 5000
start_date = datetime(2024, 1, 1)
date_list = [start_date + timedelta(days=int(x)) for x in np.random.randint(0, 365, size=n_orders)]

product_ids = [f"P{str(i).zfill(4)}" for i in range(1, 101)]
categories = ["Electronics", "Apparel", "Home", "Beauty", "Books", "Sports"]
cities = ["Mumbai", "Delhi", "Bengaluru", "Chennai", "Kolkata", "Hyderabad"]

data = []
for i in range(n_orders):
    order_id = f"O{100000 + i}"
    order_date = date_list[i]
    customer_id = f"C{random.randint(1000, 3000)}"
    product_id = random.choice(product_ids)
    category = np.random.choice(categories, p=[0.2, 0.2, 0.2, 0.15, 0.15, 0.1])
    price = round(np.random.exponential(scale=40) + (10 if category=="Electronics" else 0), 2)
    quantity = int(np.clip(np.random.poisson(1.2) + 1, 1, 10))
    city = random.choice(cities)
    data.append([order_id, order_date, customer_id, product_id, category, price, quantity, city])

df = pd.DataFrame(data, columns=["order_id","order_date","customer_id","product_id","category","price","quantity","city"])
