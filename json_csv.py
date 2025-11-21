import json
import pandas as pd

with open("data/dataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

rows = []
for intent in data["intents"]:
    tag = intent["tag"]
    responses = intent["responses"]

    if isinstance(responses, str):
        responses = [responses]

    for pattern in intent["patterns"]:
        for response in responses:
            rows.append({
                "tag": tag,
                "pattern": pattern,
                "response": response
            })

df = pd.DataFrame(rows)

df.to_csv("dataset_univ.csv", index=False, encoding="utf-8")
print("✅ JSON berhasil dikonversi ke CSV: dataset_univ.csv")
