import pandas as pd
from bs4 import BeautifulSoup

import pandas as pd
from bs4 import BeautifulSoup

print("📥 Load dataset...")
df = pd.read_csv("data/dataset_univ.csv")

print("🧹 Cleaning dataset...")

cleaned_patterns = []
for text in df["pattern"]:
    if pd.isna(text):
        cleaned_patterns.append("")
    else:
        text = BeautifulSoup(str(text), "html.parser").get_text()
        text = " ".join(text.split())
        cleaned_patterns.append(text.strip())
df["pattern"] = cleaned_patterns

cleaned_responses = []
for text in df["response"]:
    if pd.isna(text):
        cleaned_responses.append("")
    else:
        text = BeautifulSoup(str(text), "html.parser").get_text()
        text = " ".join(text.split())
        cleaned_responses.append(text.strip())
df["response"] = cleaned_responses

df.drop_duplicates(inplace=True)
df.dropna(subset=["pattern", "response"], inplace=True)

print("💾 Save cleaned dataset...")
df.to_csv("data/dataset_clean.csv", index=False, encoding="utf-8")
print("✅ Preprocessing selesai! Data tersimpan di data/dataset_clean.csv")