from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
import re

class EmpresaBase(BaseModel):
    nome: str
    cnpj: str
    endereco: str
    cidade: str
    estado: str
    cep: str
    telefone: Optional[str] = None
    email: Optional[str] = None
    inscricao_estadual: Optional[str] = None

    @validator('cnpj')
    def validate_cnpj(cls, v):
        # Remove caracteres não numéricos
        cnpj_limpo = re.sub(r'[^\d]', '', v)
        if len(cnpj_limpo) != 14:
            raise ValueError('CNPJ deve ter 14 dígitos')
        return v

    @validator('cep')
    def validate_cep(cls, v):
        # Remove caracteres não numéricos
        cep_limpo = re.sub(r'[^\d]', '', v)
        if len(cep_limpo) != 8:
            raise ValueError('CEP deve ter 8 dígitos')
        return v

    @validator('estado')
    def validate_estado(cls, v):
        if len(v) != 2:
            raise ValueError('Estado deve ter 2 caracteres')
        return v.upper()

class EmpresaCreate(EmpresaBase):
    pass

class EmpresaUpdate(BaseModel):
    nome: Optional[str] = None
    cnpj: Optional[str] = None
    endereco: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None
    inscricao_estadual: Optional[str] = None

class EmpresaResponse(EmpresaBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
