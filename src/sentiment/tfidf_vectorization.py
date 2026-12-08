import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

project_path=Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "processed" / "cleaned_review.csv"
df=pd.read_csv(file_path)

print("\nCLEANED REVIEW DATASET LOADED")
print("Dataset Shape:",df.shape)

print("\nMissing values:")
print(df["Cleaned_Review"].isnull().sum())

print("\nHANDLING MISSING REVIEWS")

df["Cleaned_Review"]=df["Cleaned_Review"].fillna("").astype(str).str.strip()
df = df[df["Cleaned_Review"] != ""].copy()

print("\nDataSet Shape After cleaning:", df.shape)

print("\nTF-IDF FEATURE EXTRACTION")

vectorizer=TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

tfidf_matrix=vectorizer.fit_transform(df["Cleaned_Review"])
feature_names=vectorizer.get_feature_names_out()

print("\nTF-IDF Matrix Shape:")
print(tfidf_matrix.shape)

print("\nTotal Features:")
print(len(feature_names))

print("\nFirst 20 Features:")
print(feature_names[:20])

print("\nFirst Review TD-IDF Values:")
print(tfidf_matrix[0].toarray())

print("\nTF-IDF FEATURE EXTRACTION COMPLETED")