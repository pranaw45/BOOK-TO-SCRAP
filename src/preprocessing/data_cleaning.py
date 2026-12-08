import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "complete_books.csv"
df=pd.read_csv(file_path)

print("STEP - 1 MISSING VALUES")
print("\nOriginal Dataset shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nEmpty Values:")
empty_values=df.astype("string").apply(
    lambda col: col.str.strip().eq("").sum()
)
print(empty_values)

print("\nTotal Empty Values:")
print(empty_values.sum())

print("STEP - 2 DUPLICATE DATA CHECK")

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDuplicate Product URLs:")
print(df["Product_URL"].duplicated().sum())

print("\nDuplicate Product UPCs:")
print(df["UPC"].duplicated().sum())

print("\nDuplicate Titles:")
duplicate_titles = df[df["Title"].duplicated(keep=False)]
print(duplicate_titles[["Title","UPC","Product_URL"]])


print("STEP 3 -DATA TYPE CONVERTION")

print("\nOriginal Price Values:")
print(df["Price"].head(10).tolist())

df["Price"]= pd.to_numeric(
    df["Price"].astype("string")
    .str.replace("Â£", "", regex=False)
    .str.replace("£","",regex=False)
    .str.strip(),
    errors="coerce"
)

df["Rating"]=df["Rating"].map({
    "One":1,
    "Two":2,
    "Three":3,
    "Four":4,
    "Five":5
})

df["Availability"] = pd.to_numeric(
    df["Availability"].astype("string").str.extract(
        r"\((\d+) available\)"
    )[0],
    errors="coerce"
)

df["Rating"]=df["Rating"].astype("Int64")
df["Availability"]=df["Availability"].astype("Int64")

print("\nUpdated Data Types:")
print(df.dtypes)

print("STEP 4 - PRICE VALIDATION")

print("\nInvalid Prices:")
print(df[df["Price"].isnull() | (df["Price"]<=0)])

print("\nPrice Range:")
print("Minimum Price:",df["Price"].min())
print("Maximum Price:",df["Price"].max())

print("STEP - 5 RATING VALIDATION")

print("\nRating Values:")
print(df["Rating"].value_counts().sort_index())

print("\nInvalid Rating:")
print(df[~df["Rating"].isin([1,2,3,4,5])])

print("STEP - 6 AVAILABILITY VALIDATION")

print("\nStock Quantity:")
print(df["Availability"].value_counts().sort_index())

print("\nInvalid Stock Values:")
print(df[df["Availability"].isnull() | (df["Availability"]<0)])

print(" STEP 7 - CATEGORY CLEANING")

df["Category"]=df["Category"].str.strip()

print("\nUnqiue Category:")
print(df["Category"].unique())

print("\nCategory Counts:")
print(df["Category"].value_counts())

print("STEP 8 - TEXT CLEANING")

df["Title"]=df["Title"].str.strip()
df["Description"]=df["Description"].str.strip()

print("\nEmpty titles:")
print(df["Title"].eq("").sum())

print("\nEmpty Description")
print(df["Description"].eq("").sum())


print("STEP - 9 URL VALIDATION")

print("\nInvalid Product URLs:")
print((~df["Product_URL"].str.startswith("https://", na=False)).sum())
print("\nInvalid Image URLs:")
print((~df["Image_URL"].str.startswith("https://",na=False)).sum())

print("STEP - 10 FINAL VALIDATION")

print("\nFinal DataSet Shape:")
print(df.shape)

print("\nFinal Data Types:")
print(df.dtypes)


print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nPrice Range")
print(df["Price"].min(), df["Price"].max())

print("\nRating Values")
print(df["Rating"].value_counts().sort_index())

print("\nStock Range:")
print(df["Availability"].min(), df["Availability"].max())


print("STEP -11 : SAVED CLEANED DATA")

output_path=(
    project_path / "data" / "processed" / "cleaned_books.csv"
)

output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print("\nCleaned Dataset Saved Successfully!")
print("Saved Location:", output_path)