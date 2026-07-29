import faiss
import pickle
import ollama
import numpy as np

# Load FAISS index
index = faiss.read_index(
    "vectorstore/index.faiss"
)

# Load chunks
with open(
    "vectorstore/chunks.pkl",
    "rb"
) as f:

    chunks = pickle.load(f)

question = input("Ask a question: ")

# Create embedding for question
response = ollama.embeddings(
    model="nomic-embed-text",
    prompt=question
)

query_embedding = np.array(
    [response["embedding"]],
    dtype="float32"
)

# Search top 3 chunks
distances, indices = index.search(
    query_embedding,
    3
)

print("\nTop Matches:\n")

for idx in indices[0]:

    print("=" * 50)

    print(chunks[idx])

    print("\n")