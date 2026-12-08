import pandas as pd
from pathlib import Path

project_path=Path(__file__).resolve().parents[2]

file_path=project_path / "data" / "processed" / "complete_books.csv"

df=pd.read_csv(file_path)

print("DATASET OVERVIEW")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst and Last records")
print(df.head())
print(df.tail())

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())


print("\nDuplicate Records")
print("Duplicate rows:", df.duplicated().sum())

print("\nDuplicate Book URLs")
print("Duplicate URLs:", df["Product_URL"].duplicated().sum())

print("Unique titles:", df["Title"].nunique())
print("Unique UPCs:", df["UPC"].nunique())
print("Unique categories", df["Category"].nunique())
print("Unique ratings:", df["Rating"].nunique())

print("Rating values:")
print(df["Rating"].value_counts())

print("\nAvailability values:")
print(df["Availability"].value_counts())

print("\nCategory values:")
print(df["Category"].value_counts())

print("Invalid product URLs:",
      (~df["Product_URL"].str.startswith("https://")).sum())

print("Invalid image URLs:",
      (~df["Image_URL"].str.startswith("https://")).sum())



#       //Step 1: Dataset loading
# [ ] Step 2: Dataset dimensions
# [ ] Step 3: Column names
# [ ] Step 4: First and last records
# [ ] Step 5: Data types
# [ ] Step 6: Missing values
# [ ] Step 7: Duplicate records
# [ ] Step 8: Unique values
# [ ] Step 9: Data consistency
# [ ] Step 10: URL validity