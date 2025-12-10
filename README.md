# 📊 Budget RAG Pipeline — Retrieval-Augmented Generation System for Budget Speech Q&A

A production-ready **Retrieval-Augmented Generation (RAG)** system built to answer questions from large textual documents such as the **Government Budget Speech**.  
This project demonstrates **industry-level RAG architecture**, including:

- Document ingestion & text chunking  
- Embedding generation  
- Vector database storage (Chroma)  
- Query-time semantic search  
- Context-aware LLM responses  
- Modular, scalable codebase  

The system is optimized for **long PDF documents**, enabling accurate, context-rich Q&A.

---

## 🚀 Features

### 🔍 Intelligent Retrieval
- Extracts text from long PDFs (Budget Speech)
- Splits text into semantic chunks
- Stores vector embeddings in a persistent Chroma DB
- Retrieves only the most relevant passages for each query

### 🧠 RAG Pipeline (Context + LLM)
- Retrieves context → feeds into LLM → generates answer  
- Supports **Ollama models**, OpenAI, or HuggingFace LLMs  
- Ensures grounded, document-based responses  

### 📁 Modular Architecture
- `ingest.py` → ingestion + embedding + persistence  
- `app.py` → main RAG app for user queries  
- `notebooks/` → research and experimentation  
- `persist/` → persistent vector database storage

### 📘 Notebook + Script Support
- Jupyter Notebooks for experimentation  
- Python scripts for production execution  

---

## 🏗 Architecture Overview

mathematica
Copy code
       ┌───────────────┐
       │ PDF Document   │
       └───────┬───────┘
               │ Extract Text (PyPDF)
       ┌───────▼────────┐
       │ Text Chunking   │
       └───────┬────────┘
               │ Generate Embeddings (Sentence Transformers)
       ┌───────▼────────┐
       │ Chroma VectorDB │
       └───────┬────────┘
               │ Retrieve Top-k Chunks
       ┌───────▼────────┐
       │   LLM (Ollama)  │
       └───────┬────────┘
               │ Construct Answer
       ┌───────▼────────┐
       │ Final Response  │
       └─────────────────┘
yaml
Copy code

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd budget_rag_clean
2️⃣ Create a virtual environment
bash
Copy code
python -m venv .venv
.\.venv\Scripts\activate   # Windows
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
🗂 Folder Structure
powershell
Copy code
budget_rag_clean/
│
├── app/
│   ├── ingest.py        # Document ingestion & embedding pipeline
│   ├── app.py           # RAG query application
│
├── notebooks/
│   ├── ingest.ipynb     # Notebook version of ingestion pipeline
│   ├── app.ipynb        # Notebook version of RAG querying
│
├── data/
│   └── docs/
│       └── budget_speech.pdf   # (ignored in Git — downloaded manually)
│
├── persist/              # Vector DB storage (ignored in Git)
│
├── .gitignore
├── README.md
└── requirements.txt
📥 Adding Your Own Documents
Place PDFs inside:

bash
Copy code
data/docs/
Example:

bash
Copy code
data/docs/budget_speech.pdf
If you add a new document, re-run:

bash
Copy code
python app/ingest.py
This regenerates embeddings and updates the vector database.

▶️ Usage
1️⃣ Ingest the document (run once)
bash
Copy code
python app/ingest.py
This will:

Load the PDF

Chunk text

Generate embeddings

Store them inside persist/

2️⃣ Start the RAG Query App
bash
Copy code
python app/app.py
Then enter questions like:

arduino
Copy code
"What are the key highlights of India's 2024 budget?"
"Explain the fiscal deficit targets."
"What schemes received increased allocation?"
🧪 Example Query
User:

sql
Copy code
What are the major reforms introduced in the 2024 budget?
RAG System:

pgsql
Copy code
The 2024 budget introduces reforms focused on infrastructure spending,
MSME credit expansion, renewable energy investment, and an updated tax
slab system aimed at easing compliance. Additional emphasis is placed on
agriculture modernization and digital governance improvements.
(Generated using retrieved context from PDF)

🧰 Tech Stack
Component	Library / Tool
PDF Extraction	PyPDF
Embedding Model	Sentence Transformers
Vector Store	ChromaDB
LLM	Ollama (phi-3, llama3, etc.)
Chunking	LangChain Text Splitters
Persistence	Chroma Disk Storage
Notebooks	Jupyter / IPython

🔐 Environment Variables (Optional)
Create a .env file if you use OpenAI or HuggingFace tokens:

ini
Copy code
OPENAI_API_KEY=your_key_here
HF_TOKEN=your_key_here
.env is ignored by Git for security.

🚀 Future Improvements
🔎 Hybrid search (BM25 + embeddings)

🗂 Multi-document RAG

🌐 Streamlit UI for interactive Q&A

⚡ GPU-accelerated embeddings

🧠 Support for SQL-based semantic retrieval

🧩 RAG evaluation with RAGAS

🤝 Contributing
Pull requests and improvements are welcome!
Feel free to open issues for:

Bugs

Feature requests

Documentation updates

📄 License
This project is open-source under the MIT License.

yaml
Copy code

---

# 🎉 **Your README is ready. Next step: upload to GitHub.**

When you're ready, run:

```bash
git init
git add .
git commit -m "Initial commit: Budget RAG pipeline"
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main