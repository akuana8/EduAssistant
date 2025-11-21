# src/rag_pipeline.py

from src.semantic_search import semantic_search
from groq import Groq
import os


client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def rag_pipeline(query: str, top_k: int = 3):
    
    results = semantic_search(query, top_k=top_k)
    if not results:
        return "❌ Maaf, saya belum punya jawaban untuk itu."

    context = "\n".join([f"[{r.tag}] {r.pattern} → {r.response}" for r in results])

    
    prompt = f"""
Kamu adalah asisten customer service yang ramah dan membantu.
Jawablah pertanyaan user dengan jelas dan singkat, gunakan konteks berikut jika relevan:

Konteks:
{context}

Pertanyaan:
{query}

Jawaban:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  
        messages=[
            {"role": "system", "content": "Kamu adalah asisten customer service yang ramah dan informatif."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=512,
        temperature=0.3,
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    q = "Ada nomor buat kontak pusat bahasa di kampus?"
    print("❓ Query:", q)
    print("💬 Jawaban:", rag_pipeline(q))