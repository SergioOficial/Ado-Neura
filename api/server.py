from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="IA-Porject API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])
MODEL_DIR = Path(__file__).resolve().parents[1] / "model" / "output"


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    reply: str
    model: str = "IA-Porject experimental"


@app.get("/health")
def health():
    return {"status": "ok", "model_ready": (MODEL_DIR / "config.json").exists()}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not (MODEL_DIR / "config.json").exists():
        raise HTTPException(status_code=503, detail="El modelo aún no está entrenado o no está instalado en el servidor.")
    try:
        from inference.chat import generate
        reply = generate(f"Usuario: {request.message}\nAsistente:")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"No se pudo generar la respuesta: {type(exc).__name__}") from exc
    return ChatResponse(reply=reply or "Todavía no tengo una respuesta fiable. Estoy en fase experimental.")
