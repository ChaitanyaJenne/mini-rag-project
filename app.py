from flask import Flask, request, jsonify
from flask_cors import CORS
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

app = Flask(__name__)
CORS(app)

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Load FAISS index + chunks
index = faiss.read_index("index.faiss")
chunks = np.load("chunks.npy", allow_pickle=True)

# 🔍 Retrieve relevant chunks
def retrieve(query, k=2):
    query_vec = model.encode([query])
    distances, indices = index.search(query_vec, k)
    return [chunks[i] for i in indices[0]]

# 🤖 SAFE ANSWER GENERATION (NO API - NO ERROR)
def generate_answer(context, query):
    # Simple grounded answer generation (rule-based fallback)
    if context.strip() == "":
        return "No relevant information found in documents."

    return f"Based on the documents: {context}"

# 🌐 API Endpoint
@app.route("/ask", methods=["POST"])
def ask():
    query = request.json["query"]
    print("Query received:", query)

    # Step 1: Retrieve
    retrieved_chunks = retrieve(query)

    # Step 2: Generate Answer
    context_text = " ".join(retrieved_chunks)
    answer = generate_answer(context_text, query)

    return jsonify({
        "retrieved_context": retrieved_chunks,
        "answer": answer
    })

# ▶ Run app
if __name__ == "__main__":
    app.run(debug=True)