# ==============================
# 🏦 Bank of America Data Generator
# ==============================

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from faker import Faker
import uuid

fake = Faker()

# ----------------------------------------
# 📍 Branch Generator
# ----------------------------------------

# Base coordinates for major cities
city_coords = {
    "New York": (40.7128, -74.0060),
    "Chicago": (41.8781, -87.6298),
    "Dallas": (32.7767, -96.7970),
    "San Francisco": (37.7749, -122.4194),
    "Seattle": (47.6062, -122.3321),
    "Miami": (25.7617, -80.1918)
}

# Mapping cities to regions
regions = {
    "New York": "East",
    "Chicago": "Midwest",
    "Dallas": "South",
    "San Francisco": "West",
    "Seattle": "West",
    "Miami": "South"
}

# Operating hours per branch
hours = ["9:00 AM - 5:00 PM", "10:00 AM - 6:00 PM", "11:00 AM - 7:00 PM"]

def jitter_coords(lat, lon):
    """Add small random variation to coordinates."""
    lat += np.random.normal(0, 0.01)
    lon += np.random.normal(0, 0.01)
    return round(lat, 6), round(lon, 6)

def generate_branches(n):
    """Generate n branch records with region, location, staff size, and coordinates."""
    locations = list(city_coords.keys())
    branch_data = []
    for i in range(1, n + 1):
        location = random.choice(locations)
        base_lat, base_lon = city_coords[location]
        lat, lon = jitter_coords(base_lat, base_lon)
        branch_data.append({
            "branch_id": f"BR{i:03}",
            "location": location,
            "region": regions[location],
            "operating_hours": random.choice(hours),
            "staff_count": np.random.randint(8, 30),
            "latitude": lat,
            "longitude": lon
        })
    return pd.DataFrame(branch_data)

# ----------------------------------------
# 👥 Customer Generator
# ----------------------------------------

def generate_customers(branches_df, n):
    """Generate n customers linked to existing branches."""
    customer_data = []
    account_types = ["Savings", "Checking", "Credit", "Business"]

    for i in range(1, n + 1):
        account_type = random.choice(account_types)
        if account_type == "Savings":
            balance = round(np.random.uniform(1000, 5000), 2)
        elif account_type == "Checking":
            balance = round(np.random.uniform(100, 10000), 2)
        elif account_type == "Credit":
            balance = round(np.random.uniform(-1000, 5000), 2)
        else:
            balance = round(np.random.uniform(1000, 50000), 2)

        assigned_branch = branches_df.sample(1).iloc[0]["branch_id"]

        customer_data.append({
            "customer_id": f"C{i:04}",
            "name": fake.name(),
            "age": np.random.randint(18, 80),
            "account_type": account_type,
            "account_balance": balance,
            "branch_id": assigned_branch
        })
    return pd.DataFrame(customer_data)

# ----------------------------------------
# 💰 Transaction Generator
# ----------------------------------------

def generate_transactions(customers_df, n=1000):
    """Generate financial transactions for given customers."""
    transaction_types = ["Deposit", "Withdrawal", "Transfer", "Bill"]
    transactions = []

    for i in range(1, n + 1):
        customer = customers_df.sample(1).iloc[0]
        customer_id = customer["customer_id"]
        branch_id = customer["branch_id"]
        transaction_type = random.choice(transaction_types)

        if transaction_type == "Deposit":
            amount = round(np.random.uniform(100, 5000), 2)
        elif transaction_type == "Withdrawal":
            amount = round(np.random.uniform(20, 1000), 2)
        elif transaction_type == "Transfer":
            amount = round(np.random.uniform(10, 2000), 2)
        else:
            amount = round(np.random.uniform(5, 500), 2)

        days_offset = np.random.randint(0, 30)
        hours_offset = np.random.randint(0, 24)
        txn_time = datetime.now() - timedelta(days=days_offset, hours=hours_offset)

        transactions.append({
            "transaction_id": f"T{i:06}",
            "customer_id": customer_id,
            "branch_id": branch_id,
            "amount": amount,
            "transaction_type": transaction_type,
            "timestamp": txn_time.strftime('%Y-%m-%d %H:%M:%S')
        })

    return pd.DataFrame(transactions)

# ----------------------------------------
# 💻 Digital Platforms Generator
# ----------------------------------------

def generate_digital_platforms(n):
    """Simulate active digital banking platforms and issues."""
    platform_types = ["Mobile App", "Online Banking", "ATM Network", "SMS Banking", "API Gateway"]
    platform_data = []

    for i in range(1, n + 1):
        p_type = platform_types[i % len(platform_types)]
        if p_type == "Mobile App":
            users = np.random.randint(50000, 300000)
        elif p_type == "Online Banking":
            users = np.random.randint(30000, 150000)
        elif p_type == "ATM Network":
            users = np.random.randint(10000, 80000)
        elif p_type == "SMS Banking":
            users = np.random.randint(5000, 20000)
        else:
            users = np.random.randint(10000, 50000)

        issues = np.random.poisson(lam=3)
        platform_data.append({
            "platform_id": f"DP{i:03}",
            "platform_type": p_type,
            "active_users": users,
            "issues_reported": issues
        })
    return pd.DataFrame(platform_data)

# ----------------------------------------
# 🧑‍💼 Employee Performance Generator
# ----------------------------------------

def generate_employee_performance(branches_df, n):
    """Simulate employee KPIs per branch."""
    employees = []

    for i in range(1, n + 1):
        branch = branches_df.sample(1).iloc[0]
        branch_id = branch["branch_id"]
        employees.append({
            "employee_id": f"E{i:04}",
            "branch_id": branch_id,
            "performance_score": round(np.random.normal(loc=4.0, scale=0.5), 2),
            "tasks_completed": np.random.randint(30, 200),
            "customer_feedback_score": round(np.random.uniform(5, 10), 1)
        })
    return pd.DataFrame(employees)

# ----------------------------------------
# 📟 Cost Records Generator
# ----------------------------------------

def generate_costs(branches_df, digital_df, n=100):
    """Create cost entries linked to branches or digital platforms."""
    cost_types = ["Maintenance", "Staff", "Technology", "Support"]
    costs = []

    for i in range(1, n + 1):
        is_branch = random.choice([True, False])
        cost_type = random.choice(cost_types)

        if cost_type == "Maintenance":
            amount = round(np.random.uniform(500, 20000), 2)
        elif cost_type == "Staff":
            amount = round(np.random.uniform(2000, 50000), 2)
        elif cost_type == "Technology":
            amount = round(np.random.uniform(1000, 30000), 2)
        else:
            amount = round(np.random.uniform(500, 10000), 2)

        branch_id = None
        platform_id = None
        if is_branch:
            branch_id = branches_df.sample(1).iloc[0]["branch_id"]
        else:
            platform_id = digital_df.sample(1).iloc[0]["platform_id"]

        timestamp = datetime.now() - timedelta(days=np.random.randint(0, 60))

        costs.append({
            "cost_id": f"COST{i:04}",
            "branch_id": branch_id,
            "platform_id": platform_id,
            "cost_type": cost_type,
            "amount": amount,
            "timestamp": timestamp.strftime('%Y-%m-%d')
        })
    return pd.DataFrame(costs)

# ----------------------------------------
# 🚀 Final Aggregation Function
# ----------------------------------------

def generate_final_data(
    num_branches=30,
    num_customers=1000,
    num_transactions=10000,
    num_platforms=4,
    num_employees=100,
    num_costs=250
):
    """Orchestrates all generators and saves results to Delta-ready JSON directories."""
    branches_df = generate_branches(num_branches)
    print("✅ Generated Branches")

    customers_df = generate_customers(branches_df, num_customers)
    print("✅ Generated Customers")

    transactions_df = generate_transactions(customers_df, num_transactions)
    print("✅ Generated Transactions")

    digital_df = generate_digital_platforms(num_platforms)
    print("✅ Generated Digital Platforms")

    performance_df = generate_employee_performance(branches_df, num_employees)
    print("✅ Generated Employee Performance")

    costs_df = generate_costs(branches_df, digital_df, num_costs)
    print("✅ Generated Costs")

    output_path = "./output/rohith_bronze_staging"
    spark.createDataFrame(branches_df).write.mode("overwrite").format("json").save(f"{output_path}/branches/")
    spark.createDataFrame(customers_df).write.mode("overwrite").format("json").save(f"{output_path}/customers/")
    spark.createDataFrame(transactions_df).write.mode("overwrite").format("json").save(f"{output_path}/transactions/")
    spark.createDataFrame(digital_df).write.mode("overwrite").format("json").save(f"{output_path}/digital_platforms/")
    spark.createDataFrame(performance_df).write.mode("overwrite").format("json").save(f"{output_path}/employee_performance/")
    spark.createDataFrame(costs_df).write.mode("overwrite").format("json").save(f"{output_path}/costs/")

    return {
        "branches": branches_df,
        "customers": customers_df,
        "transactions": transactions_df,
        "digital_platforms": digital_df,
        "employee_performance": performance_df,
        "costs": costs_df
    }


# Trigger generation when script runs
if __name__ == "__main__":
    final_data = generate_final_data()
