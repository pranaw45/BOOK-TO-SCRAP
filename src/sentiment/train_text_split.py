import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

project_path=Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "cleaned_review.csv"
df=pd.read_csv(file_path)

print("\nDATASET LOADED")
print("Original Dataset Shape:", df.shape)

print("\nHANDLING MISSING REVIEWS")
df["Cleaned_Review"]=df["Cleaned_Review"].fillna("").astype(str).str.strip()
df=df[df["Cleaned_Review"]!=""].copy()
print("Cleaned Dataset Shape:", df.shape)

print("\nTF-IDF FEATURE EXTRACTION")

vectorizer=TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

X=vectorizer.fit_transform(df["Cleaned_Review"])
y=df["Sentiment"]

print("\nINPUT FEATURES SHAPE:")
print(X.shape)

print("\nTARGET LABEL SHAPE:")
print(y.shape)

print("\nTRAIN-TEST SPLITTING")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTRAINING DATA SHAPE:")
print(X_train.shape)

print("\nTESTING DATA SHAPE:")
print(y_test.shape)

print("\nTRAINING SENTIMENT DISTRIBUTION:")
print(y_train.value_counts())

print("\nTESTING SENTIMENT DISTRIBUTION:")
print(y_test.value_counts())

print("\nTRAIN-TEST SPLIT COMPLETED!")