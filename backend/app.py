from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import ollama
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = SentenceTransformer("all-MiniLM-L6-v2")

# Load existing vector database
index = faiss.read_index("vectorstore/index.faiss")

with open("vectorstore/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


@app.get("/")
def home():
    return {"message": "AI PDF Chatbot running"}


# -------------------------
# Upload PDF
# -------------------------
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    contents = await file.read()

    os.makedirs("data", exist_ok=True)
    filepath = f"data/{file.filename}"

    with open(filepath, "wb") as f:
        f.write(contents)

    reader = PdfReader(filepath)

    text = ""
    for page in reader.pages:
        text += page.extract_text()

    chunk_size = 500
    new_chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

    embeddings = model.encode(new_chunks)
    embeddings = np.array(embeddings).astype("float32")

    index.add(embeddings)

    chunks.extend(new_chunks)

    faiss.write_index(index, "vectorstore/index.faiss")

    with open("vectorstore/chunks.pkl", "wb") as f:
        pickle.dump(chunks, f)

    return {"message": "PDF uploaded and indexed successfully"}


# -------------------------
# Ask Question
# -------------------------
@app.post("/ask")
def ask_question(question: str):

    query_embedding = model.encode([question])
    query_embedding = np.array(query_embedding).astype("float32")

    D, I = index.search(query_embedding, k=3)

    context = ""
    for i in I[0]:
        context += chunks[i] + "\n"

    prompt = f"""
Answer the question using the context.

Context:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"answer": response["message"]["content"]}