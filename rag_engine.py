# careerAssistant/rag_engine.py
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Embeddings nesnesi (Gemini API ile çalışır)
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")

def hazirla_retriever(pdf_yolu: str):
    """
    Belirtilen PDF dosyasını okur, parçalar, ChromaDB'ye indeksler ve retriever döner.
    """
    loader = PyPDFLoader(pdf_yolu)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = splitter.split_documents(docs)

    vector_store = Chroma.from_documents(docs, embeddings)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    return retriever