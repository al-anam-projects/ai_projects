from fastapi import FastAPI
from app.routes.chat import router as chat_router

app = FastAPI(
    title="AI Text Q&A API",
    version = "1.0.0"
)

app.include_router(chat_router,prefix="/api/chat",tags=["Chat"])


@app.get("/")
def hello():
    return "zaheer"

