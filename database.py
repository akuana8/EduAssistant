from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
import csv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print("ENV Loaded:")
print("Database URL:", DATABASE_URL)


engine = create_engine(DATABASE_URL)

with engine.connect() as conn:

    conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))


    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS knowledge_base (
        id SERIAL PRIMARY KEY,
        tag VARCHAR,
        pattern TEXT,
        response TEXT
    );
    """))

    with open('data/dataset_clean.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            conn.execute(
                text("INSERT INTO knowledge_base (tag, pattern, response) VALUES (:tag, :pattern, :response)"),
                {"tag": row['tag'], "pattern": row['pattern'], "response": row['response']}
            )

    conn.commit()

print("✅ Database dan table berhasil dibuat, data sudah dimasukkan")
