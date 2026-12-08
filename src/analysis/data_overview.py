import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "cleaned_books.csv"
df=pd.read_csv(file_path)

print("\nDataSet loaded successfully")

print("\nDATASET DIMENSION")

print("Dataset Shape:",df.shape)
print("Total Rows:",df.shape[0])
print("Total Columns:",df.shape[1])

print("\nCOLUMN NAMES")

print(df.columns.tolist())

print("\nFirst and Last Records")
print(df.head())
print(df.tail())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")

print(df.isnull().sum())

print("\nTOTAL MISSING VALUES")

print(df.isnull().sum().sum())

print("\nDUPLICATED RECORDS")

print("Duplicate rows:",df.duplicated().sum())
print("Duplicate URLs:",df["Product_URL"].duplicated().sum())
print("Duplicate UPCs:",df["UPC"].duplicated().sum())

print("\nUNIQUE VALUES")

print("Unique Titles:",df["Title"].nunique())
print("Unique UPCs:",df["UPC"].nunique())
print("Unique Categories:",df["Category"].nunique())
print("Unique Ratings:",df["Rating"].nunique())

print("\nRating Values:")
print(df["Rating"].value_counts())

print("\nCategory values:")
print(df["Category"].value_counts())

print("\nAvailability Values:")
print(df["Availability"].value_counts())

print("\nDATA CONSISTENCY")

print("Empty Titles:",df["Title"].astype("string").str.strip().eq("").sum())
print("Empty Description:",df["Description"].astype("string").str.strip().eq("").sum())
print("Invalid prices:",(df["Price"].isnull() | (df["Price"]<=0)).sum())
print("Invalid ratings:",(~df["Rating"].isin([1,2,3,4,5])).sum())
print("Invalid Availability:",(df["Availability"].isnull() | (df["Availability"]<=0)).sum())

print("\nURL VALIDITY")

print("Invalid Product URLs:",(~df["Product_URL"].str.startswith("https://",na=False)).sum())
print("Invalid Image URLs",(~df["Image_URL"].str.startswith("https://",na=False)).sum())

print("\nDATASET OVERVIEW COMPLETED!")