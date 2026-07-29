# 🤖 AI Course Copilot (RAG)

An AI-powered Retrieval-Augmented Generation (RAG) assistant built during the **Himshikhar Agentic AI Residential Program at IIT Mandi**. The application allows users to ask natural language questions about course materials and receive context-aware answers generated using a locally hosted Large Language Model (LLM).

---

## 📖 Overview

AI Course Copilot is a document question-answering system that enables students to interact with lecture notes, research papers, assignments, and course materials through conversational AI.

Instead of relying on keyword matching, the application uses **Retrieval-Augmented Generation (RAG)** to retrieve the most relevant document chunks before generating responses, resulting in more accurate and context-aware answers.

The project is completely local and uses **Ollama** for inference, eliminating the need for paid APIs.

---

## ✨ Features

- 📄 Chat with course PDFs using natural language
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic search with FAISS Vector Database
- 🤖 Local LLM inference using Ollama
- 📚 Source references for generated answers
- 📥 Download generated responses
- 🌙 Dark Mode interface
- ⚡ Fast document retrieval and response generation
- 📂 Supports multiple PDFs simultaneously

---

## 🏗️ System Architecture

```
Course PDFs
      │
      ▼
PDF Loader
      │
      ▼
Text Chunking
      │
      ▼
Embedding Generation
      │
      ▼
FAISS Vector Database
      │
      ▼
Similarity Search
      │
      ▼
Relevant Context
      │
      ▼
Ollama (LLM)
      │
      ▼
AI Generated Answer
```

---

## 📸 Application

### Home Interface

> *(Add a screenshot here)*

---

### Asking Questions

The assistant can answer questions such as:

- What is Retrieval-Augmented Generation?
- Explain Perceptron.
- What topics have been covered?
- Summarize today's lecture.
- Explain CNN.
- What are Hyperparameters?

---

### Response Generation

Each response includes:

- AI-generated explanation
- Context retrieved from documents
- Source references
- Option to download the answer

---

## 🛠 Tech Stack

### Programming Language

- Python

### AI / Machine Learning

- LangChain
- Ollama
- FAISS
- Vector Embeddings
- Retrieval-Augmented Generation (RAG)

### Frontend

- Streamlit

### Document Processing

- PyPDF

### Other Libraries

- Pickle
- NumPy

---

## 📂 Project Structure

```
RAG-course-copilot/
│
├── app.py                 # Streamlit application
├── build_index.py         # Creates FAISS vector index
├── search.py              # Similarity search
├── rag_chat.py            # RAG pipeline
├── requirements.txt
│
├── assets/
│   └── logo.png
│
├── utils/
│   ├── config.py
│   └── rag.py
│
├── data/
│   └── README.md
│
└── vectorstore/
```

---

## ⚙️ How It Works

1. Upload course PDFs into the `data/` folder.
2. Run the indexing script.
3. Documents are split into chunks.
4. Embeddings are generated.
5. FAISS stores the vectors.
6. User asks a question.
7. Relevant chunks are retrieved.
8. Ollama generates the final answer using the retrieved context.

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/devanshixzz/RAG-course-copilot.git
```

Move into the project

```bash
cd RAG-course-copilot
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Ollama

Download from:

https://ollama.com/

Pull the required models

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Generate the vector database

```bash
python build_index.py
```

Launch the application

```bash
streamlit run app.py
```

---

## 📚 Sample Questions

- What is RAG?
- Explain Transformer Architecture.
- Explain Perceptron.
- Summarize Day 4 lecture.
- What are Hyperparameters?
- Explain Attention Mechanism.
- Compare CNN and RNN.
- List all topics covered in the course.

---

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Semantic Search
- Local LLM Deployment
- Prompt Engineering
- LangChain Pipelines
- Streamlit Application Development
- Document Question Answering Systems

---

## 📌 Future Improvements

- Support multiple LLM providers
- Chat history memory
- Hybrid Search (BM25 + Vector Search)
- Image understanding from PDFs
- Citation highlighting
- Multi-user authentication
- Conversation export
- Deploy using Docker

---

## 👩‍💻 Author

**Devanshi Patel**

B.Tech Computer Science & Design

GitHub:
https://github.com/devanshixzz

LinkedIn:
https://www.linkedin.com/in/devanshi-patel-804022264/

---

## 📜 Acknowledgement

This project was developed as part of the **Himshikhar Agentic AI Residential Program conducted by IIT Mandi**, where participants explored Large Language Models, Retrieval-Augmented Generation, Agentic AI systems, and modern AI application development.

---

⭐ If you found this project interesting, consider giving it a star!
