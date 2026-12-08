import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_path=Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "cleaned_books.csv"
df=pd.read_csv(file_path)

print("DataSet loaded successfully")

output_path=project_path / "visualizations"
output_path.mkdir(parents=True, exist_ok=True)

print("\nPRICE DISTRIBUTION HISTOGRAM")

plt.figure(figsize=(10,6))
plt.hist(
    df["Price"],
    bins=10,
    edgecolor="black"
)
plt.title("Book Price Distribution")
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")

plt.grid(axis="y", linestyle="--" , alpha=0.5)
plt.savefig(output_path / "price_distribution.png")

plt.show()

print("\nPrice Distribution chart saved successfully!")