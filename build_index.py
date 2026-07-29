from pypdf import PdfReader
import os
import ollama
import faiss
import numpy as np
import pickle

# ==========================
# CONFIG
# ==========================

PDF_FOLDER = "data"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

chunks = []

# ==========================
# LOAD PDFs
# ==========================

print("Loading PDFs...")

for file in os.listdir(PDF_FOLDER):

    if not file.endswith(".pdf"):
        continue

    pdf_path = os.path.join(
        PDF_FOLDER,
        file
    )

    print(f"Processing: {file}")

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted + "\n"

    # ==========================
    # OVERLAPPING CHUNKING
    # ==========================

    start = 0

    while start < len(text):

        chunk = text[
            start:start + CHUNK_SIZE
        ]

        chunk = (
            chunk.encode(
                "utf-8",
                errors="ignore"
            )
            .decode("utf-8")
        )

        if len(chunk.strip()) > 0:

            chunks.append(
                {
                    "source": file,
                    "text": chunk
                }
            )

        start += (
            CHUNK_SIZE -
            CHUNK_OVERLAP
        )

print(
    f"\nTotal Chunks Created: {len(chunks)}"
)

# ==========================
# CREATE EMBEDDINGS
# ==========================

print("\nGenerating embeddings...\n")

embeddings = []

for idx, chunk in enumerate(chunks):

    print(
        f"Embedding chunk "
        f"{idx + 1}/{len(chunks)}"
    )

    try:

        response = ollama.embeddings(
            model="nomic-embed-text",
            prompt=chunk["text"]
        )

        embeddings.append(
            response["embedding"]
        )

    except Exception as e:

        print(
            f"\nError in chunk "
            f"{idx + 1}"
        )

        print(e)

# ==========================
# NUMPY
# ==========================

embeddings = np.array(
    embeddings,
    dtype="float32"
)

# ==========================
# NORMALIZE FOR COSINE SEARCH
# ==========================

faiss.normalize_L2(
    embeddings
)

print(
    f"\nEmbeddings Created: "
    f"{len(embeddings)}"
)

# ==========================
# FAISS INDEX
# ==========================

dimension = len(
    embeddings[0]
)

index = faiss.IndexFlatIP(
    dimension
)

index.add(
    embeddings
)

# ==========================
# SAVE
# ==========================

os.makedirs(
    "vectorstore",
    exist_ok=True
)

faiss.write_index(
    index,
    "vectorstore/index.faiss"
)

with open(
    "vectorstore/chunks.pkl",
    "wb"
) as f:

    pickle.dump(
        chunks,
        f
    )

print("\nFAISS index saved!")
print("Chunks saved!")
print(
    f"Final chunk count: "
    f"{len(chunks)}"
)