from flask import Flask, render_template, send_file
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RAW_FILE = os.path.join(BASE_DIR, "Ecommerce_raw.csv")
CLEAN_FILE = os.path.join(BASE_DIR, "cleaned_ecommerce.csv")


def clean_data():

    df = pd.read_csv(RAW_FILE)

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Detect common column-name variations
    aliases = {
        "order_id": ["order_id", "orderid", "order_number"],
        "date": ["date", "order_date"],
        "category": ["category", "product_category"],
        "city": ["city", "location"],
        "quantity": ["quantity", "qty"],
        "unit_price": ["unit_price", "price", "unitprice"],
        "payment": ["payment", "payment_method", "payment_type"]
    }

    rename_map = {}

    for standard, variations in aliases.items():
        for column in variations:
            if column in df.columns:
                rename_map[column] = standard
                break

    df = df.rename(columns=rename_map)

    required = list(aliases.keys())

    missing_columns = [
        column for column in required
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Original data-quality statistics
    original_rows = len(df)
    missing_values = int(df.isna().sum().sum())
    duplicate_count = int(df.duplicated().sum())

    # Remove duplicates
    df = df.drop_duplicates().copy()

    # Clean text columns
    for column in ["category", "city", "payment"]:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.title()
        )

    # Standardize common city spelling errors
    df["city"] = df["city"].replace({
        "Hydrabad": "Hyderabad",
        "Bangalor": "Bangalore",
        "Banglore": "Bangalore",
        "Mumabi": "Mumbai",
        "Delhii": "Delhi",
        "Chennnai": "Chennai"
    })

    # Handle missing text values
    df["city"] = df["city"].fillna("Unknown")
    df["payment"] = df["payment"].fillna("Unknown")

    # Convert dates
    df["date"] = pd.to_datetime(
        df["date"],
        format="mixed",
        errors="coerce",
        dayfirst=True
    )

    # Convert numeric columns
    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"],
        errors="coerce"
    )

    # Count invalid values
    invalid_quantity = int(
        (
            df["quantity"].isna() |
            (df["quantity"] <= 0)
        ).sum()
    )

    invalid_price = int(
        (df["unit_price"] <= 0).sum()
    )

    # Remove invalid quantities
    df = df[df["quantity"] > 0].copy()

    # Treat invalid prices as missing
    df.loc[df["unit_price"] <= 0, "unit_price"] = float("nan")

    # Fill missing prices using category median
    category_median = df.groupby("category")[
        "unit_price"
    ].transform("median")

    df["unit_price"] = df["unit_price"].fillna(
        category_median
    )

    # Remove rows that still cannot be analyzed
    df = df.dropna(
        subset=[
            "order_id",
            "category",
            "quantity",
            "unit_price"
        ]
    ).copy()

    # Calculate revenue
    df["revenue"] = (
        df["quantity"] * df["unit_price"]
    )

    # Month column
    df["month"] = df["date"].dt.to_period("M").astype("string")
    df["month"] = df["month"].fillna("Unknown")

    # Revenue outliers using IQR
    q1 = df["revenue"].quantile(0.25)
    q3 = df["revenue"].quantile(0.75)

    iqr = q3 - q1

    upper_limit = q3 + 1.5 * iqr

    outlier_count = int(
        (df["revenue"] > upper_limit).sum()
    )

    # Export cleaned dataset
    df.to_csv(CLEAN_FILE, index=False)

    profile = {
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "missing_values": missing_values,
        "duplicates": duplicate_count,
        "invalid_quantity": invalid_quantity,
        "invalid_price": invalid_price,
        "outliers": outlier_count
    }

    return df, profile


@app.route("/")
def dashboard():

    df, profile = clean_data()

    # ==================================
    # ORDER ANALYSIS
    # ==================================

    order_counts = (
        df.groupby("category")["order_id"]
        .nunique()
        .sort_values(ascending=False)
    )

    total_orders = int(
        df["order_id"].nunique()
    )

    most_ordered_category = order_counts.idxmax()
    highest_order_count = int(order_counts.max())

    least_ordered_category = order_counts.idxmin()
    lowest_order_count = int(order_counts.min())

    # ==================================
    # REVENUE ANALYSIS
    # ==================================

    category_revenue = (
        df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    total_revenue = float(
        df["revenue"].sum()
    )

    highest_revenue_category = category_revenue.idxmax()
    highest_revenue = float(category_revenue.max())

    lowest_revenue_category = category_revenue.idxmin()
    lowest_revenue = float(category_revenue.min())

    average_order_value = (
        total_revenue / total_orders
        if total_orders else 0
    )

    # ==================================
    # QUANTITY ANALYSIS
    # ==================================

    quantity_counts = (
        df.groupby("category")["quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    total_quantity = int(
        df["quantity"].sum()
    )

    most_purchased_category = quantity_counts.idxmax()
    highest_quantity = int(quantity_counts.max())

    # ==================================
    # CITY ANALYSIS
    # ==================================

    city_revenue = (
        df.groupby("city")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    top_city = city_revenue.idxmax()
    top_city_revenue = float(city_revenue.max())

    # ==================================
    # PAYMENT ANALYSIS
    # ==================================

    payment_counts = (
        df.groupby("payment")["order_id"]
        .nunique()
        .sort_values(ascending=False)
    )

    top_payment = payment_counts.idxmax()
    top_payment_count = int(payment_counts.max())

    # ==================================
    # MONTHLY REVENUE
    # ==================================

    monthly_revenue = (
        df[df["month"] != "Unknown"]
        .groupby("month")["revenue"]
        .sum()
        .sort_index()
    )

    # ==================================
    # DASHBOARD RECORDS
    # ==================================

    records = df[
        [
            "order_id",
            "date",
            "category",
            "city",
            "quantity",
            "unit_price",
            "payment",
            "revenue"
        ]
    ].copy()

    records["date"] = (
        records["date"]
        .dt.strftime("%d-%m-%Y")
        .fillna("Unknown")
    )

    records = records.where(
        pd.notna(records),
        None
    )

    # ==================================
    # AI AGENT KNOWLEDGE
    # ==================================

    knowledge = {
        "totalOrders": total_orders,
        "totalRevenue": total_revenue,
        "averageOrderValue": average_order_value,
        "totalQuantity": total_quantity,

        "mostOrderedCategory": most_ordered_category,
        "highestOrderCount": highest_order_count,

        "leastOrderedCategory": least_ordered_category,
        "lowestOrderCount": lowest_order_count,

        "highestRevenueCategory": highest_revenue_category,
        "highestRevenue": highest_revenue,

        "lowestRevenueCategory": lowest_revenue_category,
        "lowestRevenue": lowest_revenue,

        "mostPurchasedCategory": most_purchased_category,
        "highestQuantity": highest_quantity,

        "topCity": top_city,
        "topCityRevenue": top_city_revenue,

        "topPayment": top_payment,
        "topPaymentCount": top_payment_count,

        "duplicates": profile["duplicates"],
        "missingValues": profile["missing_values"],
        "invalidQuantity": profile["invalid_quantity"],
        "invalidPrice": profile["invalid_price"],
        "outliers": profile["outliers"],
        "originalRows": profile["original_rows"],
        "cleanedRows": profile["cleaned_rows"]
    }

    return render_template(
        "dashboard.html",

        total_orders=total_orders,
        total_revenue=total_revenue,
        average_order_value=average_order_value,
        total_quantity=total_quantity,

        profile=profile,
        knowledge=knowledge,

        category_labels=category_revenue.index.tolist(),
        category_values=category_revenue.tolist(),

        order_labels=order_counts.index.tolist(),
        order_values=order_counts.tolist(),

        payment_labels=payment_counts.index.tolist(),
        payment_values=payment_counts.tolist(),

        month_labels=monthly_revenue.index.tolist(),
        month_values=monthly_revenue.tolist(),

        cities=city_revenue.head(5).items(),

        records=records.to_dict(orient="records")
    )


@app.route("/download")
def download():

    if not os.path.exists(CLEAN_FILE):
        clean_data()

    return send_file(
        CLEAN_FILE,
        as_attachment=True,
        download_name="cleaned_ecommerce.csv"
    )


if __name__ == "__main__":
    app.run(debug=True)