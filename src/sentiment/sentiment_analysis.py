import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

project_path = Path(__file__).resolve().parents[2]

file_path = project_path / "data" / "processed" / "sentiment_results.csv"
df = pd.read_csv(file_path)

print("SENTIMENT RESULTS LOADED")
print("Dataset Shape:", df.shape)

print("\nSENTIMENT DISTRIBUTION")

sentiment_counts=df["Actual_Sentiment"].value_counts()
print(sentiment_counts)

plt.figure(figsize=(8,5))
sns.barplot(
    x=sentiment_counts.index,
    y=sentiment_counts.values
)

plt.title("Actual Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.tight_layout()

output_path= project_path / "visualizations"
output_path.mkdir(parents=True, exist_ok=True)
plt.savefig(output_path / "sentiment_distribution.png")
plt.show()

print("Sentiment distribution chart saved successfully!")


print("\nACTUAL VS PREDICTED SENTIMENT")

comparision=pd.crosstab(
    df["Actual_Sentiment"],
    df["Predicted_Sentiment"]
)
print(comparision)

comparision.plot(
    kind="bar",
    figsize=(9,5)
)

plt.title("Actual vs Predicted Sentiment")
plt.xlabel("Actual Sentiment")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.legend(title="Predicted Sentiment")
plt.tight_layout()

plt.savefig(output_path / "actual_vs_predicted_sentiment.png")
plt.show()

print("\nActual vs Predicted chart saved successfully!")

from sklearn.metrics import confusion_matrix

print("\nCONFUSTION MATRIX HEATMAP")

actual=df["Actual_Sentiment"]
predicted=df["Predicted_Sentiment"]

cm=confusion_matrix(
    actual,
    predicted,
    labels=["Negative", "Neutral", "Positive"]
)

print(cm)

plt.figure(figsize=(7,5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Negative", "Neutral", "Positive"],
    yticklabels=["Negative", "Neutral", "Positive"]
)

plt.title("Sentiment Classification Confusion Matrix")
plt.xlabel("Predicted Sentiment")
plt.ylabel("Actual Sentiment")

plt.tight_layout()
plt.savefig(output_path / "sentiment_confusion_matrix.png")
plt.show()
print("\nConfustion matrix heatmap saved successfully!")