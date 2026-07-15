# 📚 DocuMind

> **Your Intelligent Documentation Companion powered by Retrieval-Augmented Generation (RAG).**

DocuMind is an AI-powered documentation assistant that enables users to chat with technical documents using Retrieval-Augmented Generation (RAG). Instead of relying solely on an LLM's knowledge, DocuMind retrieves the most relevant information from uploaded documentation and generates accurate, context-aware responses with source references.

This project is being built to understand and implement the complete RAG pipeline from scratch, focusing on the core concepts behind modern AI-powered search systems.

---

## ✨ Features

* 📄 Upload and index documentation (PDF, Markdown, TXT)
* 🔍 Semantic search using vector embeddings
* 🤖 AI-powered question answering
* 📌 Source citations for every response
* 💬 Conversational chat interface
* ⚡ FastAPI backend
* 🎨 React frontend
* 🗂️ FAISS-based vector database
* 📈 Scalable architecture designed for production

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* Uvicorn
* Pydantic

### AI & RAG

* Sentence Transformers
* FAISS
* Google Gemini API *(or OpenAI)*
* LangChain *(planned)*

### Frontend

* React
* Tailwind CSS

### Tools

* Git & GitHub
* Postman
* VS Code

---

## 🏗️ Project Structure

```text
DocuMind/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── services/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── data/
│   │   ├── documents/
│   │   └── vector_store/
│   │
│   ├── tests/
│   ├── requirements.txt
│   ├── .env
│   └── README.md
│
├── frontend/
│
└── README.md
```

---

## 🧠 System Architecture

```text
                     User
                       │
                       ▼
              React Frontend
                       │
                       ▼
               FastAPI Backend
                       │
        ┌──────────────┴──────────────┐
        │                             │
        ▼                             ▼
Document Processing              LLM (Gemini)
        │                             ▲
        ▼                             │
Text Chunking                         │
        │                             │
        ▼                             │
Embedding Generation                  │
        │                             │
        ▼                             │
    FAISS Vector Store ───────────────┘
               │
               ▼
      Semantic Retrieval
               │
               ▼
     Context-Aware Response
```

---

## 🚀 Roadmap

### Phase 1 — RAG Fundamentals

* [x] Project Setup
* [ ] Document Loader
* [ ] Text Chunking
* [ ] Embedding Generation
* [ ] FAISS Vector Store
* [ ] Semantic Retrieval

### Phase 2 — AI Integration

* [ ] Prompt Engineering
* [ ] Gemini Integration
* [ ] Response Generation
* [ ] Source Citations

### Phase 3 — Frontend

* [ ] Chat Interface
* [ ] Document Upload
* [ ] Conversation History
* [ ] Loading States

### Phase 4 — Production Features

* [ ] Multi-document Support
* [ ] Metadata Filtering
* [ ] Streaming Responses
* [ ] Logging
* [ ] Docker Support
* [ ] Deployment

---

## ⚙️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/<your-username>/DocuMind.git

cd DocuMind
```

### Backend Setup

```bash
cd backend

python -m venv venv
```

Activate the virtual environment.

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` directory.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run the backend.

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000
```

Swagger Docs:

```
http://127.0.0.1:8000/docs
```

---

## 🎯 Learning Objectives

This project is focused on mastering the complete Retrieval-Augmented Generation (RAG) workflow, including:

* Document ingestion
* Text preprocessing
* Chunking strategies
* Embedding generation
* Vector similarity search
* Prompt engineering
* Grounded AI responses
* Source attribution
* Evaluation and optimization of retrieval quality

---

## 📌 Future Improvements

* Hybrid Search (BM25 + Vector Search)
* Cross-Encoder Reranking
* OCR Support for Scanned PDFs
* Markdown & HTML Ingestion
* Webpage Crawling
* Multi-modal RAG
* Authentication & User Management
* Cloud Vector Databases (Pinecone/Qdrant)
* Docker & Kubernetes Deployment

---

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome. Feel free to fork the repository, open issues, or submit pull requests.

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful or interesting, consider giving it a ⭐ on GitHub. It helps others discover the project and motivates further development.
