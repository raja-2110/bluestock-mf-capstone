import pandas as pd
from sqlalchemy import create_engine
import os

# Create database connection
db_path = os.path.abspath("data/db/bluestock_mf.db")
engine = create_engine(f"sqlite:///{db_path}")

# Load datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")

nav_history = pd.read_csv(
    "data/processed/nav_history_cleaned.csv"
)

investor_transactions = pd.read_csv(
    "data/processed/investor_transactions_cleaned.csv"
)

scheme_performance = pd.read_csv(
    "data/processed/scheme_performance_cleaned.csv"
)

# Load into SQLite
fund_master.to_sql(
    "dim_fund",
    engine,
    if_exists="replace",
    index=False
)

nav_history.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

investor_transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

scheme_performance.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("Database Loaded Successfully!")