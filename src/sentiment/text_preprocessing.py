import pandas as pd
import re
import html
from pathlib import Path

project_path=Path(__file__).resolve().parents[2]
file_path=project_path / "data" / "external" / "review_dataset.csv"
df=pd.read_csv(file_path)
print("REVIEW DATASET LOADED")
print("Original Dataset Shape:",df.shape)

def clean_text(text):

    text=str(text)
    text=html.unescape(text)                #html entities->normal text
    text=text.lower()                       #text->lowercase
    text=re.sub(r"http\S+|www\S+","",text)  #remove unwanted text pts
    text=re.sub(r"<.*?>","",text)
    text=re.sub(r"[^a-zA-Z'\s]","",text)
    text=text.strip()                       #remove space at beginning and end 

    return text

print("\nTEXT PREPROCESSING")
df["Cleaned_Review"]=df["Review"].apply(clean_text)

print("\nOriginal Review:")
print(df["Review"].iloc[0])

print("\nCleaned Review")
print(df["Cleaned_Review"].iloc[0])

print("\nOriginal Dataset Shape:", df.shape)

output_path=project_path/ "data" / "processed" / "cleaned_review.csv"
df.to_csv(output_path, index=False)

print("\nCleaned review dataset saved successfully")
print("Output Location:", output_path)

