import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_path = Path(__file__).resolve().parents[2]
file_path = project_path / "data" / "processed" / "cleaned_books.csv"
df=pd.read_csv(file_path)

output_path = project_path / "visualizations"
output_path.mkdir(parents=True, exist_ok=True)

print("\nCATEGORY DISTRIBUTION")

category_counts=df["Category"].value_counts()
print(category_counts.head(10))

plt.figure(figsize=(12,7))

plt.bar(
    category_counts.head(10).index,
    category_counts.head(10).values,
    edgecolor="black"
)

plt.title("Top 10 Book Category by Number of Books")
plt.xlabel("Book Category")
plt.ylabel("Number of Books")
plt.xticks(rotation=45, ha="right")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(output_path / "category_distribution.png")
plt.show()
print("\nCategory distribution chart saved successfully!")



print("\nAVERAGE PRICE BY CATEGORY")

average_price=df.groupby("Category")["Price"].mean().sort_values(ascending=False)

print("\nTop 10 Categoty by Average Price:")
print(average_price.head(10))

plt.figure(figsize=(12,7))

plt.bar(
    average_price.head(10).index,
    average_price.head(10).values,
    edgecolor="black"
)
plt.title("Top 10 Category by Average Book Price")
plt.xlabel("Book Category")
plt.ylabel("Average Price(£)")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y",linestyle="--" ,alpha=0.5)

plt.tight_layout()
plt.savefig(output_path / "average_price_by_category.png")
plt.show()

print("\nAverage price by category chart saved successfully!")

print("\nSTOCK AVAILABILITY ANALYSIS")

stock_counts=df["Availability"].value_counts().sort_index()
print("\nStock Quantity Distribution:")
print(stock_counts)

plt.figure(figsize=(10,6))
plt.bar(
    stock_counts.index,
    stock_counts.values,
    edgecolor="black"
)
plt.title("Book Stock Availability Distribution")
plt.xlabel("Available Stock Quanity")
plt.ylabel("Number of Books")
plt.xticks(stock_counts.index)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(output_path / "stock_distribution.png")
plt.show()
print("\nStock Distribution chart saved successfully!")

print("\nAVERAGE RATING BY CATEGORY")

average_rating=df.groupby("Category")["Rating"].mean()
print("\nTop 10 Categories by Average Rating:")
print(average_rating.head(10))

plt.figure(figsize=(12,7))
plt.bar(
    average_rating.head(10).index,
    average_rating.head(10).values,
    edgecolor="black"
)
plt.title("Top 10 Category by Average Book Rating")
plt.xlabel("Book Category")
plt.ylabel("Average Rating")

plt.xticks(rotation=45, ha="right")
plt.ylim(0,5)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(output_path / "average_rating_by_category.png")
plt.show()

print("\nAverage rating by category chart saved successfully!")