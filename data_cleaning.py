import pandas as pd

# Load raw data
df = pd.read_csv("raw_data.csv")

print("===== ORIGINAL DATA =====")
print(df)

# Remove duplicate records
df = df.drop_duplicates()

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Remove extra spaces
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Standardize department names
df["department"] = df["department"].str.upper()

# Convert age to numeric
df["age"] = pd.to_numeric(df["age"], errors="coerce")

# Handle missing age
df["age"] = df["age"].fillna(df["age"].median())

# Standardize email
df["email"] = df["email"].str.lower()

# Display missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\n===== CLEANED DATA =====")
print(df)

print("\nData cleaning completed successfully!")