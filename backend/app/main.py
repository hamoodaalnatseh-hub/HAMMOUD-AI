from fastapi import FastAPI

app = FastAPI(title="HAMMOUD AI")

@app.get("/")
async def home():
    return {"status": "HAMMOUD AI is running", "owner": "Hammoud"}

@app.get("/health")
async def health():
    return {"status": "ok", "phase": "2 - Backend Started"}

@app.post("/chat")
async def chat(data: dict):
    message = data.get("message", "")
    return {"reply": f"HAMMOUD AI سمعك: {message} - العقل شغال!"}
