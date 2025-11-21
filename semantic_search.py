from sentence_transformers import SentenceTransformer
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def semantic_search(query, top_k=3):
    emb = model.encode([query])[0].tolist()
    emb_str = "[" + ",".join(f"{x:.6f}" for x in emb) + "]"

    with engine.connect() as conn:
        sql = f"""
            SELECT id, tag, pattern, response,
                   embedding <-> '{emb_str}'::vector AS distance
            FROM knowledge_base
            ORDER BY embedding <-> '{emb_str}'::vector
            LIMIT {top_k};
        """
        result = conn.execute(text(sql))
        return result.fetchall()

if __name__ == "__main__":
    q = "Hai, apa kabar?"
    results = semantic_search(q, top_k=3)
    print("🔎 Query:", q)
    for r in results:
        print(f"[{r.tag}] {r.pattern} → {r.response} (dist={r.distance:.4f})")


