# 🤖 AI PDF Knowledge Assistant

An AI-powered document assistant that allows users to upload PDF files and ask questions using natural language.

Built using **Gemini API + RAG (Retrieval Augmented Generation) + FAISS Vector Search**.

## 🚀 Features

* 📄 Upload PDF documents
* 🔍 Intelligent document search using RAG
* 🤖 AI-generated answers using Gemini
* 💬 Chat-style conversation
* ⚡ Fast similarity search with FAISS
* 🖥️ Interactive Streamlit interface

## 🧠 How It Works

```
PDF Document
      ↓
Text Extraction
      ↓
Text Chunking
      ↓
Embeddings Generation
      ↓
FAISS Vector Database
      ↓
User Question
      ↓
Relevant Context Retrieval
      ↓
Gemini AI Response
```

## 🛠️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* LangChain
* FAISS
* PyPDF

## 📂 Project Structure

```
AI-PDF-Knowledge-Assistant/

│
├── main.py
├── vector.py
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/sayoojsk28/AI_PDF_ASSISTANT.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run main.py
```

## 💡 Use Cases

* 📚 Study material assistant
* 🏢 Company document assistant
* 📑 Research paper analysis
* 📋 Policy/document search

## 🔮 Future Improvements

* Multiple PDF support
* Source page citations
* Persistent vector database
* Deployment
* Advanced chat memory

## 👨‍💻 Author

Built as an AI application project using modern LLM technologies.
