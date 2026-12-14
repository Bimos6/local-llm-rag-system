import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from sklearn.feature_extraction.text import TfidfVectorizer

# Загружаем переменные из файла .env
load_dotenv()

def get_retriever(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    splits = text_splitter.split_documents(docs)
    
    texts = [d.page_content for d in splits]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts).toarray()
    
    embeddings = FakeEmbeddings(size=matrix.shape[1])
    vectorstore = FAISS.from_documents(splits, embeddings)
    return vectorstore.as_retriever(search_kwargs={"k": 2})

def ask_question(question: str, retriever):
    llm = ChatOpenAI(
        base_url=os.getenv("LLM_BASE_URL", "http://127.0.0.1:8080/v1"),
        api_key=os.getenv("LLM_API_KEY", "no-key-required"),
        model=os.getenv("LLM_MODEL", "qwen"),
        temperature=0
    )
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )
    result = qa_chain.invoke({"query": question})
    return result["result"], [d.metadata.get("page", "?") for d in result["source_documents"]]