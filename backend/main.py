from fastapi import FastAPI
from backend.api.routes import auth, chat, upload


app = FastAPI(title="Enterprise AI Copilot")


app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(upload.router)


@app.get("/")
def helth_check():
    return {"status" : "running"}