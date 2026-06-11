from fastapi import FastAPI
from app.schemas import ChatRequest
from app.memory import get_history, add_message
from app.llm import ask_gpt
from app.logger import logger

app = FastAPI()


@app.get("/")
def root():
    return {"message": "AI Assistant API Running"}


@app.post("/chat")
def chat(req: ChatRequest):
    logger.info(f"User Message: {req.message}")

    history = get_history(req.user_id)

    history.append({
        "role": "user",
        "content": req.message
    })

    response = ask_gpt(history)

    add_message(req.user_id, "user", req.message)
    add_message(req.user_id, "assistant", response)

    logger.info(f"AI Response: {response}")

    return {
        "response": response
    }
