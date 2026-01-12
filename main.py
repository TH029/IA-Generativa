from fastapi import FastAPI
from pydantic import BaseModel
from ai_service import generate_ai_response

app = FastAPI(title="IA Generativa Demo")

class Question(BaseModel):
    message: str

@app.post("/ask")
def ask_ai(question: Question):
    response = generate_ai_response(question.message)
    return {
        "question": question.message,
        "answer": response
    }
