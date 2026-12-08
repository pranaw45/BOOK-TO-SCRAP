import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_path=Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "cleaned_books.csv"
df=pd.read_csv(file_path)

output_path= project_path / "visualizations"
output_path.mkdir(parents=True, exist_ok=True)

print("\n RATING DISTRIBUTION")

rating_counts=df["Rating"].value_counts().sort_index()
print(rating_counts)

plt.figure(figsize=(10,6))
plt.bar(
    rating_counts.index,
    rating_counts.values,
    edgecolor="black"
)

plt.title("Book Rating Distribution")
plt.xlabel("Book Rating (stars)")
plt.ylabel("Number of Books")

plt.xticks([1,2,3,4,5])
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig(output_path / "rating_distribution.png")
plt.show()

print("\nRqting distribution chart saved successfully")
