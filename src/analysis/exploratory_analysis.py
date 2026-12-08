import pandas as pd
from pathlib import Path

project_path=Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "cleaned_books.csv"
df=pd.read_csv(file_path)

print("DESCRIPTIVE STATSTICAL ANALYSIS")

# 1
print("\nPRICE ANALYSIS")

print("Mean Price:",df["Price"].mean())
print("Meadin Price:",df["Price"].median())
print("Mode Price:")
print(df["Price"].mode())

print("MAXIMUM PRICE:",df["Price"].max())
print("MINIMUM PRICE:",df["Price"].min())

print("STANDARD DEVIATION:",df["Price"].std())
print("VARIANCE:",df["Price"].var())
print("\nSUMMARY STATISTICS")
print(df["Price"].describe())
print("\nANAYSIS COMPLETED")

# 2
print("\nRATING ANALYSIS")

print("Mean Rating:", df["Rating"].mean())
print("Median Rating:", df["Rating"].median())
print("Mode Rating:", df["Rating"].mode().tolist())
print("Minimum Rating:", df["Rating"].min())
print("Maximum Rating:", df["Rating"].max())

print("\nRating Frequency:")
print(df["Rating"].value_counts().sort_index())

print("\nRating Percentage")
print(df["Rating"].value_counts(normalize=True).sort_index()*100)

# 3
print("\nCATEGORY ANALYSIS")

print("\nTotal Categories:")
print(df["Category"].nunique())

print("\nBooks in Each Category:")
print(df["Category"].value_counts())

print("\nCategory with Highest no.of.books:")
print(df["Category"].value_counts().idxmax())

print("\nCategory with Lowest no.of.books:")
print(df["Category"].value_counts().idxmin())

print("\nAverage Price by category:")
print(df.groupby("Category")["Price"].mean().sort_values(ascending=False))


print("\nAverage Rating by category:")
print(df.groupby("Category")["Rating"].mean().sort_values(ascending=False))

print("\nCATEGORY ANAYSIS COMPLETED")

# 4
print("\nAVAIABILITY ANALYSIS")

print("\nTotal Books:")
print(len(df))

print("\nTotal Books in Stock:")
print((df["Availability"]>0).sum())

print("\nTotal Books out of stock:")
print((df["Availability"]==0).sum())

print("\nTotal Stock Quantity")
print(df["Availability"].sum())

print("\nAverage Stock Quantity:")
print(df["Availability"].mean())

print("\nMaximum Stock Quantity:")
print(df["Availability"].max())

print("\nMinimum Stock Quantity:")
print(df["Availability"].min())

print("\nStock Quantity Distribution:")
print(df["Availability"].value_counts().sort_index())

# 5
print("\nPRICE PATTERN ANALYSIS")

print("\nPrice Range Distribution")

price_ranges=[0,10,20,30,40,50,60]
price_labels=["0-10","10-20","20-30","30-40","40-50","50-60"]

df["Price_Range"]=pd.cut(
    df["Price"],
    bins=price_ranges,
    labels=price_labels,
    include_lowest=True
)
print(df["Price_Range"].value_counts().sort_index())

print("\nMost Common Price Range:")
print(df["Price_Range"].value_counts().idxmax())

print("\nLeast Common Price Range:")
print(df["Price_Range"].value_counts().idxmin())

print("\nPRICE PATTERN ANALYSIS COMPLETED!")

# 6
print("\nRATING PATTERN ANALYSIS")

rating_bins=[0,2,3,5]

rating_labels=[
    "Low Rating (1-2)",
    "Medium Rating (3)",
    "High Rating (4-5)"
]

df["Rating_Level"]=pd.cut(
    df["Rating"],
    bins=rating_bins,
    labels=rating_labels
)

print("\nRating Level Distribution:")
print(df["Rating_Level"].value_counts().reindex(rating_labels))

print("\nRating Level Percentage:")
print(df["Rating_Level"].value_counts(normalize=True).reindex(rating_labels)*100)

print("\nHighest Rating Books:")
print((df["Rating"]==5).sum())

print("\nLowest Rating Books:")
print((df["Rating"]==1).sum())

print("\nRATING PATTERN ANALYSIS COMPLETED!")

# 7

print("\nCATEGORY PATTERN ANALYSIS")

print("\nTOP 10 CATEGORY BY BOOK COUNT")

category_counts=df["Category"].value_counts()
print(category_counts.head(10))

print("\nBOTTOM 10 CATEGORY BY BOOK COUNT")

print(category_counts.tail(10))

print("\nTOP 10 CATEGORIES BY AVERAGE RATING:")

average_rating=df.groupby("Category")["Rating"].mean()
print(average_rating.sort_index(ascending=False).head(10))

print("\nCATEGORY PATTERN ANALYSIS COMPLETED!")

# 8

print("\nOUTLIER DETECTION")

Q1=df["Price"].quantile(0.25)
Q3=df["Price"].quantile(0.75)
IQR=Q3-Q1

lower_limit=Q1-(1.5*IQR)
upper_limit=Q3+(1.5*IQR)

print("\nFirst Quatrile (Q1):",Q1)
print("Third Quatrile (Q3):",Q3)
print("Interquatrile Range(IQR):",IQR)
print("Lower Limit:",lower_limit)
print("Upper Limit:",upper_limit)

outliers=df[
    (df["Price"]<lower_limit) | (df["Price"]>upper_limit)
]

print("\nTotal Outliers:",len(outliers))
print("\nOutliers Books:")
print(outliers[["Title","Price","Category"]])
print("\nOUTLIER DETECTION COMPLETED!")

# 9
print("\n" + "=" *50)
print("FINAL EDA SUMMARY")
print("=" *50)

print("\n1. DATASET INFORMATION")

print("Total Books:",len(df))
print("Total Categories:", df["Category"].nunique())


print("\n2. Price Finding")

print("Average Price:",round(df["Price"].mean(),2))
print("Minimum Price:",df["Price"].min())
print("Maximum Price:",df["Price"].max())


print("\n3. RATING FINDINGS")

print("Average Rating:", round(df["Rating"].mean(),2))
print("Most Common Rating:", df["Rating"].mode().tolist())


print("\n4. CATEGORY FINDING")

print("Largest Catgory:",df["Category"].value_counts().idxmax())
print("Smallest Category:",df["Category"].value_counts().idxmin())


print("\n5. STOCK FINDINGS")

print("Total Stocks:", df["Availability"].sum())
print("Average Stocks:",  round(df["Availability"].mean(),2))


print("\n6. OUTLIER FINDINGS")

print("Total Price Outliers:",len(outliers))

print("\n"+"="*50)
print("EDA COMPLETED SUCCESSFULLY")
print("="*50)