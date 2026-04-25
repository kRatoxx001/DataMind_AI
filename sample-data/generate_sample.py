"""
Generate a realistically messy sales dataset for testing CleanData Pro.
Run: python generate_sample.py
Output: dirty_sales_data.csv (5,000 rows with intentional issues)
"""

import random
import string
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

N = 5000
REGIONS = ["North America", "Europe", "APAC", "LATAM", "MEA", None, "N/A", ""]
PRODUCTS = ["Widget Pro", "Gadget Lite", "DataSuite", "CloudPack", None, "Unknown", "widget pro"]
SALES_REPS = ["Alice Johnson", "Bob Smith", "Carol White", None, "alice johnson", "BOB SMITH", "N/A"]
STATUS = ["Closed Won", "Closed Lost", "Pipeline", "Pending", None, "closed won", "CLOSED WON"]

def dirty_date(clean_date: pd.Timestamp) -> str:
    """Return date in various formats to test parsing."""
    formats = [
        "%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y",
        "%B %d, %Y", "%b %d %Y",
    ]
    return clean_date.strftime(random.choice(formats))

def messy_revenue(v: float) -> str:
    """Add currency symbols and formatting noise."""
    choices = [
        f"${v:,.2f}",
        f"${v:.0f}",
        f"{v:.2f}",
        str(round(v)),
        f"USD {v:.2f}",
    ]
    if random.random() < 0.05:
        return ""  # missing
    return random.choice(choices)

rows = []
base_date = pd.Timestamp("2022-01-01")

for i in range(N):
    date = base_date + pd.Timedelta(days=random.randint(0, 730))
    revenue = max(0, np.random.lognormal(mean=8.5, sigma=1.2))
    units = max(1, int(np.random.poisson(lam=12)))
    discount = random.uniform(0, 0.4)
    quantity = random.randint(1, 50)
    csat = round(random.uniform(1, 5), 1) if random.random() > 0.1 else None

    row = {
        "Order Date": dirty_date(date) if random.random() > 0.03 else None,
        "Region ": random.choice(REGIONS),        # trailing space in col name
        "  Product Name": random.choice(PRODUCTS), # leading spaces
        "Sales Rep": random.choice(SALES_REPS),
        "Revenue ($)": messy_revenue(revenue),
        "Units Sold": units if random.random() > 0.08 else None,
        "Discount%": f"{discount*100:.1f}%" if random.random() > 0.1 else None,
        "Quantity": quantity,
        "CSAT Score": csat,
        "Deal Status": random.choice(STATUS),
        "Notes": "".join(random.choices(string.ascii_letters + " ", k=random.randint(0, 80))) if random.random() > 0.5 else None,
    }
    rows.append(row)

df = pd.DataFrame(rows)

# Inject duplicates (5%)
dup_count = int(N * 0.05)
dup_idx = np.random.choice(df.index, size=dup_count, replace=False)
df = pd.concat([df, df.iloc[dup_idx]], ignore_index=True)

# Inject outliers in revenue
outlier_idx = np.random.choice(df.index[:N], size=20, replace=False)
for idx in outlier_idx:
    df.at[idx, "Revenue ($)"] = str(round(random.uniform(500000, 2000000), 2))

# Shuffle
df = df.sample(frac=1, random_state=99).reset_index(drop=True)

out_path = Path(__file__).parent / "dirty_sales_data.csv"
df.to_csv(out_path, index=False)
print(f"✅ Generated {len(df)} rows → {out_path}")
print(f"   Columns: {list(df.columns)}")
print(f"   Missing: {df.isnull().sum().to_dict()}")
