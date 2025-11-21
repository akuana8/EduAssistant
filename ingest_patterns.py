import pandas as pd
from sentence_transformers import SentenceTransformer
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def insert_data(row):
    text_content = row["pattern"] + " " + row["response"]
    emb = model.encode([text_content])[0].tolist()

    with engine.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO knowledge_base (tag, pattern, response, embedding)
                VALUES (:tag, :pattern, :response, :embedding)
            """),
            {"tag": row["tag"], "pattern": row["pattern"], "response": row["response"], "embedding": emb}
        )

if __name__ == "__main__":
    df = pd.read_csv("data/dataset_clean.csv")

    for _, row in df.iterrows():
        insert_data(row)

    print("✅ Semua data berhasil masuk ke Neon dengan embeddings")

