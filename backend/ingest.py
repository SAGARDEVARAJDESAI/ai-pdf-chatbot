from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle
import os

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Read PDF
reader = PdfReader("data/os.pdf")

text = ""
for page in reader.pages:
    text += page.extract_text()

# Split text into chunks
chunk_size = 500
chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

print("Total chunks:", len(chunks))

# Create embeddings
embeddings = model.encode(chunks)

# Convert to numpy
embeddings = np.array(embeddings).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

# Save index
os.makedirs("vectorstore", exist_ok=True)

faiss.write_index(index, "vectorstore/index.faiss")

# Save chunks
with open("vectorstore/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("Vector database created successfully")