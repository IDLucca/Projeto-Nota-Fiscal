from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from app.config import settings
from app.database import engine, get_db
from app.models import Base

# Criar tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Criar aplicação FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Sistema de Nota Fiscal para Padaria Quero Mais",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Endpoint raiz"""
    return {
        "message": "Sistema de Nota Fiscal - Padaria Quero Mais",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    """Endpoint de verificação de saúde"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/empresas")
async def get_empresas():
    """Endpoint para listar empresas"""
    return {
        "empresas": [
            {
                "id": 1,
                "nome": "Padaria Quero Mais",
                "cnpj": "12.345.678/0001-90",
                "endereco": "Rua das Flores, 123 - Centro"
            }
        ]
    }

@app.get("/api/produtos")
async def get_produtos():
    """Endpoint para listar produtos"""
    return {
        "produtos": [
            {
                "id": 1,
                "nome": "Pão Francês",
                "preco": 0.50,
                "categoria": "Pães"
            },
            {
                "id": 2,
                "nome": "Bolo de Chocolate",
                "preco": 15.00,
                "categoria": "Doces"
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
