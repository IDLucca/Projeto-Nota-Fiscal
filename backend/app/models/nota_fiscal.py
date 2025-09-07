from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class NotaFiscal(Base):
    __tablename__ = "notas_fiscais"
    
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(Integer, unique=True, index=True, nullable=False)
    serie = Column(String(3), default="001", nullable=False)
    modelo = Column(String(2), default="65", nullable=False)  # 65 = NFC-e
    chave_acesso = Column(String(44), unique=True, index=True, nullable=False)
    protocolo = Column(String(15), nullable=True)
    status = Column(String(20), default="Pendente", nullable=False)
    
    # Dados do cliente
    cliente_nome = Column(String, nullable=False)
    cliente_documento = Column(String(18), nullable=True)
    cliente_endereco = Column(String, nullable=True)
    
    # Valores
    subtotal = Column(Numeric(10, 2), nullable=False)
    valor_icms = Column(Numeric(10, 2), default=0, nullable=False)
    valor_pis = Column(Numeric(10, 2), default=0, nullable=False)
    valor_cofins = Column(Numeric(10, 2), default=0, nullable=False)
    total = Column(Numeric(10, 2), nullable=False)
    
    # Arquivos
    arquivo_pdf = Column(String, nullable=True)
    arquivo_xml = Column(String, nullable=True)
    
    # Relacionamentos
    empresa_id = Column(Integer, ForeignKey("empresas.id"), nullable=False)
    empresa = relationship("Empresa", back_populates="notas_fiscais")
    itens = relationship("ItemNotaFiscal", back_populates="nota_fiscal", cascade="all, delete-orphan")
    
    # Timestamps
    data_emissao = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class ItemNotaFiscal(Base):
    __tablename__ = "itens_nota_fiscal"
    
    id = Column(Integer, primary_key=True, index=True)
    numero_item = Column(Integer, nullable=False)
    quantidade = Column(Numeric(10, 3), nullable=False)
    preco_unitario = Column(Numeric(10, 2), nullable=False)
    valor_total = Column(Numeric(10, 2), nullable=False)
    
    # Relacionamentos
    nota_fiscal_id = Column(Integer, ForeignKey("notas_fiscais.id"), nullable=False)
    nota_fiscal = relationship("NotaFiscal", back_populates="itens")
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    produto = relationship("Produto")
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
