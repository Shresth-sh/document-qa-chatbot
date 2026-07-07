# 🤖 AI Document Q&A Chatbot

An AI-powered Document Question Answering system built using Retrieval-Augmented Generation (RAG).

Upload any PDF and ask questions in natural language. The application retrieves the most relevant information from the document using semantic search and generates accurate answers using Google's Gemini LLM.

---

# 🚀 Features

- 📄 Upload any PDF document
- 🧠 AI-powered Question Answering
- 🔍 Semantic Search using Embeddings
- 📚 Retrieval-Augmented Generation (RAG)
- ⚡ Fast document retrieval with FAISS
- 💬 Google Gemini 2.5 Flash integration
- 🎨 Interactive Streamlit UI
- 📥 Download generated answers

---

# 🏗️ Architecture

```
                PDF Upload
                     │
                     ▼
            PDF Text Extraction
                     │
                     ▼
               Text Chunking
                     │
                     ▼
          Gemini Embedding Model
                     │
                     ▼
              FAISS Vector Store
                     │
          User asks a Question
                     │
                     ▼
          Similarity Search (Top-K)
                     │
                     ▼
          Retrieved Relevant Context
                     │
                     ▼
             Prompt Construction
                     │
                     ▼
            Gemini 2.5 Flash LLM
                     │
                     ▼
              Final AI Answer
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| LangChain | LLM Orchestration |
| Google Gemini API | Large Language Model |
| Gemini Embeddings | Semantic Embeddings |
| FAISS | Vector Database |
| Streamlit | Frontend |
| PyPDF | PDF Processing |

---

# 📂 Project Structure

```
document-qa-chatbot/

│
├── app.py
│
├── src/
│   ├── chatbot.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── pdf_processor.py
│   ├── prompt.py
│   ├── retriever.py
│   └── vector_store.py
│
├── data/
│
├── requirements.txt
│
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Shresth-sh/document-qa-chatbot.git
```

Go inside the project

```bash
cd document-qa-chatbot
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

# 📸 Screenshots

## Home Page

(Add Screenshot Here)

---

## AI Response

(Add Screenshot Here)

---

## Retrieved Context

(Add Screenshot Here)

---

# 📈 Future Improvements

- Conversation Memory
- Multi-PDF Support
- Source Citations
- Chat History
- Voice Input
- Cloud Deployment
- Docker Support
- Authentication
- OCR Support for Scanned PDFs

---

# 👨‍💻 Developed By

**Shresth Sharma**

B.Tech Computer Science & Information Technology

KIET Group of Institutions

GitHub:
https://github.com/Shresth-sh

LinkedIn:
https://www.linkedin.com/in/shresth-sharma-42223632a/

---

⭐ If you like this project, consider giving it a star.
