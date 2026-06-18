# Basic RAG Layer-Based Chat Generation System

A modular, local Retrieval-Augmented Generation (RAG) system built with Python. This system extracts information from your PDF documents, generates semantic embeddings using Sentence-Transformers, stores them in a local Chroma vector database, and generates contextual answers to your queries using LLMs via the Groq API.

---

## 🚀 Key Features

*   **Document Processing & Chunking**: Automated loading of PDF documents using `PyPDFLoader` and intelligent text chunking with `RecursiveCharacterTextSplitter`.
*   **Semantic Embeddings**: Leverages `sentence-transformers` (specifically `BAAI/bge-small-en-v1.5` by default during ingestion) to encode document chunks into normalized vector embeddings.
*   **Vector Storage**: Utilizes **ChromaDB** as a local vector database, configured with cosine similarity space to store and index text chunks.
*   **Context Retrieval**: Implements a dedicated retrieval layer (`RAGRetriver`) to search the vector database, filter by similarity threshold, and rank findings.
*   **LLM Augmentation**: Integrates with **Groq** (using `llama-3.1-8b-instant`) to generate concise answers augmented with the retrieved context.

---

## 📁 Project Structure

```text
RAG/
│
├── data/
│   ├── pdfs/            # Put your input PDF files here
│   └── vector_store/    # ChromaDB database folder (automatically generated)
│
├── src/
│   ├── embeddings.py    # Class to load embedding models and encode text
│   ├── ingestion.py     # Main ingestion pipeline script
│   ├── main.py          # Query execution and Groq LLM response generation
│   ├── preprocessing.py # Functions for loading PDFs and splitting text chunks
│   ├── retriver.py      # Retriever class for querying the vector store
│   └── vectorstore.py   # Wrapper for initializing and adding documents to ChromaDB
│
├── .gitignore           # Ignores venvs, cache, local databases, and secrets
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation (this file)
```

---

## 🛠️ Step-by-Step Setup

Follow these steps to get the RAG system running locally:

### Step 1: Create a Virtual Environment
In the root directory, create a virtual environment to manage dependencies:
```bash
python -m venv .venv
```

### Step 2: Activate the Virtual Environment & Install Dependencies
Activate the virtual environment:
*   **Windows (PowerShell):**
    ```powershell
    .venv\Scripts\Activate.ps1
    ```
*   **Windows (CMD):**
    ```cmd
    .venv\Scripts\activate.bat
    ```
*   **macOS / Linux:**
    ```bash
    source .venv/bin/activate
    ```

Then install the required packages:
```bash
pip install -r requirements.txt
```

### Step 3: Add Your Documents
Replace the existing PDF files in `data/pdfs/` with your own PDF documents. The ingestion pipeline will automatically scan this directory.

### Step 4: Configure the Environment Variables
Create a `.env` file in the root directory of the project and add your Groq API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### Step 5: Execute Ingestion
Run the ingestion pipeline to parse the PDFs, generate embeddings, and create your local vector database:
```bash
cd src
python ingestion.py
```

### Step 6: Query the System
Run the main query script to ask questions about your documents:
```bash
python main.py
```
Type your query when prompted, and the system will retrieve relevant context and display the LLM's augmented answer.
