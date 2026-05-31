# ============================================
# SUPERMARKET SALES DATA ANALYTICS PROJECT
# Complete Fixed Version
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ============================================
# Create output folders
# ============================================

os.makedirs("output/charts", exist_ok=True)

# ============================================
# Load Dataset
# ============================================

print("Loading dataset...")

try:

    # Automatically detect separator
    df = pd.read_csv(
        "data/supermarket_sales.csv",
        sep=None,
        engine="python"
    )

    print("Dataset loaded successfully")

except Exception as e:

    print("Error loading dataset")
    print(e)
    exit()

# ============================================
# Clean column names
# ============================================

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nDetected columns:")
print(df.columns.tolist())

# ============================================
# Detect required columns automatically
# ============================================

product_col = None
city_col = None
payment_col = None
rating_col = None
date_col = None
total_col = None
gender_col = None

for col in df.columns:

    if "product" in col:
        product_col = col

    elif "city" in col:
        city_col = col

    elif "payment" in col:
        payment_col = col

    elif "rating" in col:
        rating_col = col

    elif "date" in col:
        date_col = col

    elif "total" in col:
        total_col = col

    elif "gender" in col:
        gender_col = col


print("\nDetected fields:")
print("Product:", product_col)
print("City:", city_col)
print("Payment:", payment_col)
print("Rating:", rating_col)
print("Date:", date_col)
print("Total:", total_col)
print("Gender:", gender_col)

# ============================================
# Data Cleaning
# ============================================

print("\nCleaning data...")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date safely
if date_col:

    df[date_col] = pd.to_datetime(
        df[date_col],
        errors='coerce',
        dayfirst=True
    )

    # Remove invalid dates
    df = df.dropna(subset=[date_col])

    # Create month column
    df["month"] = df[date_col].dt.month_name()

print("Data cleaned successfully")

# ============================================
# Dataset Information
# ============================================

print("\nFirst 5 records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDataset shape:")
print(df.shape)

# ============================================
# Visualization settings
# ============================================

sns.set()

# ============================================
# CHART 1 Product Sales
# ============================================

plt.figure(figsize=(10,6))

sales = df.groupby(product_col)[total_col].sum()

sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/charts/product_sales.png")

plt.show()


# ============================================
# CHART 2 Payment Distribution
# ============================================

plt.figure(figsize=(8,8))

payment = df[payment_col].value_counts()

plt.pie(
    payment,
    labels=payment.index,
    autopct="%1.1f%%"
)

plt.title("Payment Distribution")

plt.savefig("output/charts/payment_distribution.png")

plt.show()


# ============================================
# CHART 3 City Sales
# ============================================

plt.figure(figsize=(8,5))

city_sales = df.groupby(city_col)[total_col].sum()

city_sales.plot(kind="bar")

plt.title("Sales by City")

plt.xlabel("City")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("output/charts/city_sales.png")

plt.show()


# ============================================
# CHART 4 Customer Rating
# ============================================

plt.figure(figsize=(8,5))

plt.hist(
    df[rating_col],
    bins=10
)

plt.title("Customer Rating Distribution")

plt.xlabel("Rating")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("output/charts/customer_rating.png")

plt.show()


# ============================================
# CHART 5 Correlation Heatmap
# ============================================

plt.figure(figsize=(10,8))

numeric_df = df.select_dtypes(
    include=['float64','int64']
)

corr = numeric_df.corr()

sns.heatmap(
    corr,
    annot=True
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("output/charts/heatmap.png")

plt.show()


# ============================================
# CHART 6 Monthly Trend
# ============================================

if "month" in df.columns:

    plt.figure(figsize=(10,6))

    monthly = df.groupby(
        "month"
    )[total_col].sum()

    monthly.plot(
        kind='line',
        marker='o'
    )

    plt.title("Monthly Sales Trend")

    plt.xlabel("Month")
    plt.ylabel("Sales")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "output/charts/monthly_sales.png"
    )

    plt.show()


# ============================================
# CHART 7 Gender Sales
# ============================================

plt.figure(figsize=(8,5))

gender_sales = df.groupby(
    gender_col
)[total_col].sum()

gender_sales.plot(kind="bar")

plt.title("Sales by Gender")

plt.xlabel("Gender")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    "output/charts/gender_sales.png"
)

plt.show()

# ============================================
# BUSINESS INSIGHTS
# ============================================

print("\n")
print("="*50)
print("BUSINESS INSIGHTS")
print("="*50)

print(
    "\nHighest selling category:",
    sales.idxmax()
)

print(
    "Highest sales amount:",
    round(sales.max(),2)
)

print(
    "\nTop city:",
    city_sales.idxmax()
)

print(
    "Most used payment method:",
    payment.idxmax()
)

print(
    "Average customer rating:",
    round(df[rating_col].mean(),2)
)

print("\nCharts saved at:")
print("output/charts/")

print("\nProject Completed Successfully")
print("="*50)