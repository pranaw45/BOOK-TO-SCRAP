import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

project_path = Path(__file__).resolve().parents[2]
file_path = project_path / "data" / "processed" / "cleaned_review.csv"
df = pd.read_csv(file_path)

print("\nDATASET LOADED")
print("Original Dataset Shape:", df.shape)

print("\nHANDLING MISSING REVIEWS")
df["Cleaned_Review"]=df["Cleaned_Review"].fillna("").astype(str).str.strip()

df=df[df["Cleaned_Review"]!=""].copy()
print("Cleaned Dataset Shape:", df.shape)

X=df["Cleaned_Review"]
y=df["Sentiment"]

print("\nSPLITTING DATASET")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
print("Training Reviews:",len(X_train))
print("Testing Reviews:",len(X_test))

print("\nTF-IDF FEATURE EXTRACTION")

vectorizer=TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

X_train_tfidf=vectorizer.fit_transform(X_train)
X_test_tfidf=vectorizer.transform(X_test)

print("Training Features Shape:", X_train_tfidf.shape)
print("Testing Features Shape:", X_test_tfidf.shape)

print("\nLOGISTIC REGRESSION MODEL TRAINING")

model=LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
)

model.fit(X_train_tfidf, y_train)

print("Model Training Completed!")

print("\nMODEL PREDICTION")

y_pred = model.predict(X_test_tfidf)
print("\nACCURACY SCORE")

accuracy=accuracy_score(y_test, y_pred)
print("\nModel Accuracy:",accuracy)

print("\nCLASSIFICATON REPORT")
print(classification_report(y_test, y_pred))

print("\nCONFUSION MATRIX")
print(confusion_matrix(y_test, y_pred))

print("\nSAVING SENTIMENT RESULTS")

results_df=df.loc[
    X_test.index,
    ["Rating", "Summary", "Review", "Cleaned_Review"]
].copy()

results_df["Actual_Sentiment"]=y_test.values
results_df["Predicted_Sentiment"]=y_pred

output_path=project_path / "data" / "processed" / "sentiment_results.csv"
results_df.to_csv(output_path, index=False)

print("\nSentiment resuts saved successfully!")
print("Output Location:", output_path)

print("\nSaved Dataset Shape:")
print(results_df.shape)

print("\nSENTIMENT CLASSIFICATION COMPLETED!")