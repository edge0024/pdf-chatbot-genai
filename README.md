# 📄 PDF Chatbot with Generative AI

A Streamlit web app that allows you to **chat with your PDFs** using OpenAI embeddings and LangChain.  
This is my **first Generative AI hands-on project**, built after earning the **"Generative AI for Beginners"** certificate from Udemy 🎓.

---

## 🚀 Features
- 📂 **Upload PDFs** directly in the app  
- 🧠 **Extract & process text** from your documents  
- 🔍 **Generate embeddings** using OpenAI  
- 📊 **Store & search** document chunks with FAISS  
- 💬 **Ask natural language questions** and get AI-powered answers based only on your PDF content  

---

## 🛠 Tech Stack
- **Python 3.9+**
- **Streamlit** – Interactive UI  
- **LangChain** – Text processing & orchestration  
- **OpenAI API** – Embeddings & responses  
- **FAISS** – Vector search  
- **PyPDF2** – PDF parsing  
- **dotenv** – Environment variable management  

## 📦 Installation & Setup

```bash
# Clone the repository
git clone https://github.com/your-username/pdf-chatbot-genai.git
cd pdf-chatbot-genai

# Install dependencies
pip install -r requirements.txt

# Create a .env file and add your OpenAI API key
echo "API_KEY=your_openai_api_key" > .env

# Run the Streamlit app
streamlit run app.py
