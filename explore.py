import pandas as pd

# Read the raw dataset
df = pd.read_csv("data/raw/death_district_sex.csv")

# Display first 5 rows
print(df.head())

# Display dataset information
print(df.info())

# Count rows and columns
print("Dataset shape:", df.shape)

# Check missing values
print(df.isnull().sum())

# Check data types
print(df.dtypes)
import pandas as pd

df = pd.read_csv("data/raw/death_district_sex.csv")

# 1. Check column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 2. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 3. Check duplicate rows
print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

# 4. Check unique categories
print("\n--- SEX CATEGORIES ---")
print(df["sex"].unique())

# 5. Check date validity
print("\n--- DATE CHECK ---")
dates = pd.to_datetime(df["date"], errors="coerce")
print("Invalid dates:", dates.isnull().sum())

# 6. Check numeric values
print("\n--- NUMERIC CHECK ---")
print("Negative abs:", (df["abs"] < 0).sum())
print("Negative rate:", (df["rate"] < 0).sum())

# 7. Check data types
print("\n--- DATA TYPES ---")
print(df.dtypes)