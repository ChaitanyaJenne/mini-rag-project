# 🧠 Mini RAG Chatbot (Retrieval-Augmented Generation)

## 📌 Overview
This project implements a Retrieval-Augmented Generation (RAG) system that answers user queries based on internal documents.  
It retrieves relevant document chunks using semantic search and generates answers grounded strictly in the retrieved context.

---

## 🚀 Features
- 📄 Document chunking and preprocessing
- 🔍 Semantic search using FAISS
- 🧠 Embeddings using Sentence Transformers (all-MiniLM-L6-v2)
- 🤖 Context-based grounded answer generation
- 🌐 Flask backend API
- 💬 Custom chatbot UI with chat history and loading spinner
- 🔎 Transparent output (retrieved context + answer)

---

## 🏗️ Tech Stack
- Python
- FAISS (Vector Database)
- Sentence-Transformers
- Flask
- HTML, CSS, JavaScript

---

## ⚙️ How It Works

### 1️⃣ Document Processing
- Documents are split into smaller chunks
- Each chunk is converted into embeddings using:

### 2️⃣ Vector Storage
- Embeddings are stored in a FAISS index for fast similarity search

### 3️⃣ Query Processing
- User query is converted into embedding
- Top-k relevant chunks are retrieved using FAISS

### 4️⃣ Answer Generation
- Retrieved chunks are combined
- Final answer is generated strictly based on retrieved context

---

## 📁 Project Structure
mini-rag/
│
├── app.py
├── ingest.py
├── index.html
├── index.faiss
├── chunks.npy
├── README.md
└── data/
├── doc1.txt
├── doc2.txt

---

## ▶️ How to Run

### Step 1: Install Dependencies

### Step 2: Process Documents
### Step 3: Run Backend

### Step 4: Open UI
- Open `index.html` in browser
- Ask questions

---

## 💡 Example Query

---

## 🔍 Output
- Retrieved document chunks
- Final generated answer

---

## ✅ Key Highlights
- Prevents hallucination by using only retrieved context
- Ensures transparency and explainability
- Implements complete RAG pipeline

---

## 🚀 Future Improvements
- Integrate LLM (OpenAI / Ollama)
- Add PDF upload support
- Deploy online

---

## 👨‍💻 Author
Chaitanya Jenne

---

## 📌 Note
This project demonstrates understanding of embeddings, vector search, and grounded answer generation using RAG.
