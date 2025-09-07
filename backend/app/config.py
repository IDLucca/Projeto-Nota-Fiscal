import os
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./data/sistema_nota_fiscal.db"
    
    # Security
    SECRET_KEY: str = "sua_chave_secreta_aqui_123456789"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # App
    APP_NAME: str = "Sistema Nota Fiscal"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Directories
    UPLOAD_DIR: str = "./uploads"
    PDF_DIR: str = "./pdfs"
    XML_DIR: str = "./xmls"
    
    class Config:
        env_file = ".env"

# Create settings instance
settings = Settings()

# Create directories if they don't exist
def create_directories():
    """Create necessary directories"""
    directories = [
        settings.UPLOAD_DIR,
        settings.PDF_DIR,
        settings.XML_DIR,
        "./data"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)

# Create directories on import
create_directories()
