from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import documents

app = FastAPI(
    title="AI Document Assistant",
    description="API para procesar documentos con IA usando Gemini Pro",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents.router, prefix="/api/v1", tags=["documents"])


@app.get("/")
def root():
    return {"message": "AI Document Assistant funcionando 🚀", "docs": "/docs"}
