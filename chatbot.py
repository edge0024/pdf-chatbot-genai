import streamlit as st
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain_community.chat_models import ChatOpenAI

import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Access the variable
OPENAI_API_KEY = os.getenv("API_KEY")


#Upload PDF files
st.header("My first Chatbot")

with st.sidebar:
    st.title("Your Documents")
    file = st.file_uploader(" Upload a PDf file and start asking questions",
type="pdf") 

# extract the text
if file is not None: 
    pdf_reader = PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    # st.write(text)

# to break the text into chunks

    text_splitter = RecursiveCharacterTextSplitter(
        separators='\n',
        chunk_size=1500,
        chunk_overlap=150,
        length_function=len
)

    chunks = text_splitter.split_text(text)
    # st.write(chunks)



    # generate embeddings

    embeddings = OpenAIEmbeddings(
        openai_api_key=OPENAI_API_KEY,
        model="text-embedding-3-small")

 

    # creating vector store
    vector_store =FAISS.from_texts(chunks, embeddings)

    # get the user question 
    user_question = st.text_input("Ask questions about your documents")

    # do similarity search
    if user_question:
        match = vector_store.similarity_search(user_question, k=5)
        # st.write(match)

        # define llm
        llm = ChatOpenAI(
            openai_api_key = OPENAI_API_KEY,
            temperature = 0,
            max_tokens = 1000,
            model_name = "gpt-4o-mini"
            )

    
        # output resutls
        # chain-> take the question , get the relevant document, pass to llm , get the response

        
        chain = load_qa_chain(llm, chain_type="stuff")
        response = chain.run(input_documents=match, question=user_question)
        st.write(response)



        




