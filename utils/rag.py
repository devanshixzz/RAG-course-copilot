import faiss
import pickle
import ollama
import numpy as np

from utils.config import *

# ==========================
# LOAD VECTOR DB
# ==========================

index = faiss.read_index(
    VECTORSTORE_PATH
)

with open(
    CHUNKS_PATH,
    "rb"
) as f:
    chunks = pickle.load(f)

# ==========================
# ASK RAG
# ==========================

def ask_rag(question):

    # ==========================
    # EMBED QUESTION
    # ==========================

    response = ollama.embeddings(
        model=EMBED_MODEL,
        prompt=question
    )

    query_embedding = np.array(
        [response["embedding"]],
        dtype="float32"
    )

    # ==========================
    # NORMALIZE QUERY
    # ==========================

    faiss.normalize_L2(
        query_embedding
    )

    # ==========================
    # SEARCH
    # ==========================

    distances, indices = index.search(
        query_embedding,
        TOP_K
    )

    # ==========================
    # BUILD CONTEXT
    # ==========================

    context_parts = []

    sources = []

    for idx in indices[0]:

        source = chunks[idx]["source"]

        if source not in sources:
            sources.append(source)

        context_parts.append(
            chunks[idx]["text"][:700]
        )

    context = "\n\n".join(
        context_parts
    )

    # ==========================
    # PROMPT
    # ==========================

    prompt = f"""
You are Himshikhar Copilot.

Use the provided context as your primary source.

Rules:
1. Answer using the retrieved context.
2. If the context contains enough information, provide a complete answer.
3. If the user asks for a summary, combine information from all retrieved chunks.
4. If the user asks for analysis or interpretation, first summarize the content and then provide your interpretation.
5. If the answer is not present in the context, say:

I could not find that information in the uploaded documents.

Context:
{context}

Question:
{question}
"""

    # ==========================
    # GENERATE ANSWER
    # ==========================

    print("\nRetrieved Sources:")
    print(sources)

    print("\nContext Length:")
    print(len(context))
    answer = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0,
            "num_predict": 500
        }
    )

    return {
        "answer": answer["message"]["content"],
        "sources": sources
    }