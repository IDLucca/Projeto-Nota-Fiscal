from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime
from sqlalchemy.sql import func
from ..database import Base

class Produto(Base):
    __tablename__ = "produtos"
    
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String, unique=True, index=True, nullable=False)
    descricao = Column(String, nullable=False)
    preco_unitario = Column(Numeric(10, 2), nullable=False)
    unidade = Column(String(10), default="UN", nullable=False)
    ncm = Column(String(8), nullable=True)
    cfop = Column(String(4), default="5102", nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
