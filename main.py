from fastapi import FastAPI
from pydantic import BaseModel
from rag_bot import get_retriever, ask_question

app = FastAPI(title="Document QA Bot")

retriever = get_retriever("data/rules.pdf")

class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
def ask(request: QuestionRequest):
    answer, sources = ask_question(request.question, retriever)
    return {
        "answer": answer,
        "sources_pages": sources
    }