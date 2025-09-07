from pydantic import BaseModel, validator
from typing import Optional, List
from datetime import datetime
from decimal import Decimal

class ItemNotaFiscalBase(BaseModel):
    produto_id: int
    quantidade: Decimal
    preco_unitario: Decimal
    valor_total: Decimal

    @validator('quantidade')
    def validate_quantidade(cls, v):
        if v <= 0:
            raise ValueError('Quantidade deve ser maior que zero')
        return v

    @validator('preco_unitario')
    def validate_preco(cls, v):
        if v <= 0:
            raise ValueError('Preço deve ser maior que zero')
        return v

class ItemNotaFiscalCreate(ItemNotaFiscalBase):
    pass

class ItemNotaFiscalResponse(ItemNotaFiscalBase):
    id: int
    numero_item: int
    created_at: datetime

    class Config:
        from_attributes = True

class NotaFiscalBase(BaseModel):
    cliente_nome: str
    cliente_documento: Optional[str] = None
    cliente_endereco: Optional[str] = None
    empresa_id: int

    @validator('cliente_nome')
    def validate_cliente_nome(cls, v):
        if not v.strip():
            raise ValueError('Nome do cliente não pode estar vazio')
        return v.strip()

class NotaFiscalCreate(NotaFiscalBase):
    itens: List[ItemNotaFiscalCreate]

    @validator('itens')
    def validate_itens(cls, v):
        if not v:
            raise ValueError('Nota fiscal deve ter pelo menos um item')
        return v

class NotaFiscalUpdate(BaseModel):
    cliente_nome: Optional[str] = None
    cliente_documento: Optional[str] = None
    cliente_endereco: Optional[str] = None
    status: Optional[str] = None

class NotaFiscalResponse(NotaFiscalBase):
    id: int
    numero: int
    serie: str
    modelo: str
    chave_acesso: str
    protocolo: Optional[str] = None
    status: str
    subtotal: Decimal
    valor_icms: Decimal
    valor_pis: Decimal
    valor_cofins: Decimal
    total: Decimal
    arquivo_pdf: Optional[str] = None
    arquivo_xml: Optional[str] = None
    data_emissao: datetime
    created_at: datetime
    updated_at: Optional[datetime] = None
    itens: List[ItemNotaFiscalResponse] = []

    class Config:
        from_attributes = True
