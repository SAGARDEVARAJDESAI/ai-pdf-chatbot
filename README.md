# 🤖 AI PDF Chatbot

An AI-powered chatbot that allows users to upload PDF documents and ask questions based on their content. The system processes the document and returns intelligent, context-aware answers.

---

## 🚀 Features

* 📄 Upload and process PDF files
* 💬 Ask questions from the document
* 🧠 Context-aware AI responses
* ⚡ FastAPI backend for high performance
* 🔍 Semantic search using embeddings

---

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI
* **AI/LLM:** LangChain
* **Vector Store:** FAISS
* **PDF Processing:** PyPDF / PDFLoader
* **Server:** Uvicorn

---

## 📂 Project Structure

```
ai-pdf-chatbot/
│
├── backend/
│   ├── app.py
│   ├── ingest.py
│   ├── ask.py
│   └── requirements.txt
│
├── frontend/
│   └── chat.html
├── README.md
├── .gitignore
└── .env
```

---

## 🖼️ Screenshots

> Add your screenshots to a `/screenshots` folder in the repo and update paths below.
<img width="964" height="644" alt="WhatsApp Image 2026-04-20 at 12 37 30 AM" src="https://github.com/user-attachments/assets/8dd71d2a-e389-4f90-b7ba-bd49503587d7" />



---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-pdf-chatbot.git
cd ai-pdf-chatbot/backend
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

```bash
uvicorn app:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 📌 API Endpoints

### 📤 Upload PDF

```
POST /upload
```

### ❓ Ask Question

```
POST /ask
```

---

## 🧪 Example Workflow

1. Upload a PDF file
2. Ask a question like:
   *"What is Operating System?"*
3. Get AI-generated answer based on the document

---

## ⚠️ Known Issues

* Large PDFs may take time to process
* Requires valid API key
* Error handling can be improved

---

## 🌟 Future Improvements

* Multiple PDF support
* Chat history
* Frontend UI (React)
* Deployment (Render / Vercel)
* Authentication system

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Sagar Desai**
GitHub: [https://github.com/SAGARDEVARAJDESAI](https://github.com/SAGARDEVARAJDESAI)

---
