import pandas as pd

# -----------------------------
# 1. Create raw data
# -----------------------------
data = {
    "customer_id": [101, 102, 103, 104],
    "signup_date": ["2026-01-01", "2026-01-05", "2026-01-10", "2026-01-15"],
    "status": ["active", "inactive", "active", "pending"]
}

# -----------------------------
# 2. Create DataFrame
# -----------------------------
df = pd.DataFrame(data)

# -----------------------------
# 3. Transformation
#    Filter only active customers
# -----------------------------
active_customers = df[df["status"] == "active"]

# -----------------------------
# 4. Display result
# -----------------------------
print("--- Active Customers ---")
print(active_customers)



# adding this line to pull it

# adding this line to push