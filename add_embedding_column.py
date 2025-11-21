from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

with engine.begin() as conn:
    conn.execute(text("ALTER TABLE knowledge_base ADD COLUMN embedding VECTOR(1536);"))

print("✅ Column embedding berhasil ditambahkan!")
