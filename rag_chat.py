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

# Create question embedding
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

context = ""

print("\nSources Used:\n")

for idx in indices[0]:

    source = chunks[idx]["source"]
    text = chunks[idx]["text"]

    print("=" * 60)
    print(source)
    print("=" * 60)

    context += text
    context += "\n\n"

# Prompt
prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context,
say exactly:

I could not find that information in the uploaded documents.

Context:
{context}

Question:
{question}
"""

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\nAnswer:\n")

print(
    response["message"]["content"]
)