import pandas as pd

# Load dataset
df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("Original Shape:", df.shape)

# Missing values
print("\nMissing Values:\n", df.isnull().sum())

df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Remove duplicates
df = df.drop_duplicates()

# Fix data types
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

cols = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]
for c in cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

text_cols = ["OrderID", "CustomerID", "Product", "ShippingAddress",
             "PaymentMethod", "OrderStatus", "TrackingNumber",
             "CouponCode", "ReferralSource"]

for c in text_cols:
    df[c] = df[c].astype(str).str.strip()

print("\nFinal Shape:", df.shape)

# Save file
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("\nDone! Cleaned file saved.")