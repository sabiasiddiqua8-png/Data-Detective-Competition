import pandas as pd

# Load the original dataset
df = pd.read_csv("Ecommerce_raw.csv")

print("========== BEFORE CLEANING ==========")
print("Total rows:", len(df))
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# Standardize column names
df.columns = df.columns.str.strip().str.lower()

# Remove exact duplicate rows
df = df.drop_duplicates()

# Clean text columns
df["order_id"] = df["order_id"].astype("string").str.strip().str.upper()
df["category"] = df["category"].astype("string").str.strip().str.title()
df["city"] = df["city"].astype("string").str.strip().str.title()
df["payment"] = df["payment"].astype("string").str.strip().str.title()

# Convert dates to datetime
# dayfirst=True is based on the existing cleaned dataset example
df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

# Convert numerical columns
df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"],
    errors="coerce"
)

# Remove rows with missing required values
df = df.dropna(
    subset=[
        "order_id",
        "date",
        "category",
        "city",
        "quantity",
        "unit_price",
        "payment"
    ]
)

# Remove invalid transaction values
df = df[
    (df["quantity"] > 0) &
    (df["unit_price"] >= 0)
].copy()

# Convert quantity to integer if all quantities are whole numbers
if (df["quantity"] % 1 == 0).all():
    df["quantity"] = df["quantity"].astype(int)

# Create revenue column
df["revenue"] = df["quantity"] * df["unit_price"]

# Create month column
df["month"] = df["date"].dt.to_period("M").astype(str)

# Format date for CSV storage
df["date"] = df["date"].dt.strftime("%Y-%m-%d")

# Reset index
df = df.reset_index(drop=True)

print("\n========== AFTER CLEANING ==========")
print("Total rows:", len(df))
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

print("\nTotal revenue:", df["revenue"].sum())

print("\nCleaned data preview:")
print(df.head())

# Save a separate file for verification
# Do not overwrite the working dashboard dataset yet
df.to_csv("cleaned_ecommerce_recreated.csv", index=False)

print("\nCleaning completed successfully!")
print("File created: cleaned_ecommerce_recreated.csv")