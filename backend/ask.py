import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
import ollama

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("vectorstore/index.faiss")

# Load chunks
with open("vectorstore/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

while True:

    question = input("\nAsk question: ")

    # Convert question to embedding
    query_embedding = model.encode([question])
    query_embedding = np.array(query_embedding).astype("float32")

    # Search similar chunks
    D, I = index.search(query_embedding, k=3)

    context = ""
    for i in I[0]:
        context += chunks[i] + "\n"

    # Prompt for Llama3
    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    print("\nAnswer:\n")
    print(response["message"]["content"])