# 🧠 AI-Powered RAG Chatbot with Real-time Sentiment Analysis

A premium, modern web application featuring an advanced **RAG (Retrieval-Augmented Generation)** pipeline with **multi-file PDF ingestion** and **real-time sentiment analysis** powered by **DistilBERT**.

---

## ✨ Features

- **Multi-File PDF Upload & Ingestion**: Drag-and-drop or select multiple PDF files simultaneously. The backend dynamically parses, chunk-splits, embeds, and indexes the content into a shared FAISS vector store.
- **RAG-Powered Chat**: Ask questions about your uploaded documents, and the assistant will answer using context retrieved from your indexed files.
- **Real-Time Sentiment Analysis**: Analyzes the emotional tone of every message using a local `distilbert-base-uncased-finetuned-sst-2-english` transformer pipeline, returning labels (`POSITIVE`/`NEGATIVE`), confidence scores, and visual emojis (😊/😟).
- **Stunning UI/UX**: Built with an immersive glassmorphic dark interface, micro-animations, a clean sidebar, file status queues, and responsive layouts.
- **FastAPI Backend**: Built using high-performance FastAPI, LangChain, FAISS, and Hugging Face Transformers.
- **Vite + React Frontend**: Lightweight, incredibly fast, and smooth reactive components.

---

## 📂 Project Structure

```
├── backend/                  # FastAPI Backend application
│   ├── main.py               # Main application & CORS configuration
│   ├── routes/
│   │   └── rag.py            # Upload, reset, and query routes
│   └── services/
│       ├── rag.py            # LangChain PDF parsing, chunking, and FAISS indexing
│       └── sentiment.py      # DistilBERT Sentiment classifier pipeline
├── frontend/                 # Vite + React Frontend application
│   ├── src/
│   │   ├── App.jsx           # Main UI container
│   │   ├── index.css         # Modern, high-performance styling
│   │   └── hooks/
│   │       └── useChat.js    # Multi-file upload and message hook
│   └── package.json          # React dependencies
├── .env.template             # Template for API keys
├── .gitignore                # Global ignore rules (ignores .env, node_modules, etc.)
├── start_backend.bat         # Single-click backend launcher (Windows)
├── start_frontend.bat        # Single-click frontend launcher (Windows)
└── requirements.txt          # Python dependencies
```

---

## 🚀 Setup & Installation

### 1. Prerequisites
- **Python 3.10+**
- **Node.js 18+**

### 2. Backend Setup
1. Clone the repository and navigate to the project directory.
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure your environment variables:
   - Copy `.env.template` to `.env`
   - Open `.env` and fill in your active Groq API Key:
     ```env
     GROQ_API_KEY=your_actual_groq_api_key
     ```

### 3. Frontend Setup
1. Navigate to the `frontend` folder:
   ```bash
   cd frontend
   ```
2. Install npm packages:
   ```bash
   npm install
   ```

---

## 🏃 Running the Application

For a quick launch on Windows, you can double-click:
- 🚀 `start_backend.bat` to launch the Uvicorn server on port `8000`.
- 🌐 `start_frontend.bat` to launch the Vite dev server on port `5173`.

### Manual Launching:

**Backend:**
```bash
python -m uvicorn backend.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm run dev
```

Open **[http://localhost:5173](http://localhost:5173)** in your browser!

---

## 🔒 Security Best Practices
*   **Never commit `.env`**: The `.env` file is listed in `.gitignore` so your API keys are protected and will never leak to GitHub.
*   **Review templates**: `.env.template` only contains placeholder keys for safety.
