from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
from decimal import Decimal

class ProdutoBase(BaseModel):
    codigo: str
    descricao: str
    preco_unitario: Decimal
    unidade: str = "UN"
    ncm: Optional[str] = None
    cfop: str = "5102"
    is_active: bool = True

    @validator('preco_unitario')
    def validate_preco(cls, v):
        if v <= 0:
            raise ValueError('Preço deve ser maior que zero')
        return v

    @validator('codigo')
    def validate_codigo(cls, v):
        if not v.strip():
            raise ValueError('Código não pode estar vazio')
        return v.strip()

    @validator('descricao')
    def validate_descricao(cls, v):
        if not v.strip():
            raise ValueError('Descrição não pode estar vazia')
        return v.strip()

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoUpdate(BaseModel):
    codigo: Optional[str] = None
    descricao: Optional[str] = None
    preco_unitario: Optional[Decimal] = None
    unidade: Optional[str] = None
    ncm: Optional[str] = None
    cfop: Optional[str] = None
    is_active: Optional[bool] = None

class ProdutoResponse(ProdutoBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
