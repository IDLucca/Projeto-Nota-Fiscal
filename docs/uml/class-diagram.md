# Diagrama de Classes UML - Sistema de Nota Fiscal

## Visão Geral

Este documento apresenta o diagrama de classes do Sistema de Nota Fiscal modernizado.

## Classes Principais

### 1. User (Usuário)
```
┌─────────────────────────────────┐
│             User                │
├─────────────────────────────────┤
│ - id: int                       │
│ - username: string              │
│ - email: string                 │
│ - hashed_password: string       │
│ - full_name: string             │
│ - is_active: boolean            │
│ - is_superuser: boolean         │
│ - created_at: datetime          │
│ - updated_at: datetime          │
├─────────────────────────────────┤
│ + authenticate(): boolean       │
│ + create_token(): string        │
│ + verify_password(): boolean    │
└─────────────────────────────────┘
```

### 2. Empresa
```
┌─────────────────────────────────┐
│            Empresa              │
├─────────────────────────────────┤
│ - id: int                       │
│ - nome: string                  │
│ - cnpj: string                  │
│ - endereco: string              │
│ - cidade: string                │
│ - estado: string                │
│ - cep: string                   │
│ - telefone: string              │
│ - email: string                 │
│ - inscricao_estadual: string    │
│ - created_at: datetime          │
│ - updated_at: datetime          │
├─────────────────────────────────┤
│ + validate_cnpj(): boolean      │
│ + format_cnpj(): string         │
│ + get_notas_fiscais(): list     │
└─────────────────────────────────┘
```

### 3. Produto
```
┌─────────────────────────────────┐
│            Produto              │
├─────────────────────────────────┤
│ - id: int                       │
│ - codigo: string                │
│ - descricao: string             │
│ - preco_unitario: decimal       │
│ - unidade: string               │
│ - ncm: string                   │
│ - cfop: string                  │
│ - is_active: boolean            │
│ - created_at: datetime          │
│ - updated_at: datetime          │
├─────────────────────────────────┤
│ + calculate_taxes(): decimal    │
│ + format_price(): string        │
│ + validate_code(): boolean      │
└─────────────────────────────────┘
```

### 4. NotaFiscal
```
┌─────────────────────────────────┐
│          NotaFiscal             │
├─────────────────────────────────┤
│ - id: int                       │
│ - numero: int                   │
│ - serie: string                 │
│ - modelo: string                │
│ - chave_acesso: string          │
│ - protocolo: string             │
│ - status: string                │
│ - cliente_nome: string          │
│ - cliente_documento: string     │
│ - cliente_endereco: string      │
│ - subtotal: decimal             │
│ - valor_icms: decimal           │
│ - valor_pis: decimal            │
│ - valor_cofins: decimal         │
│ - total: decimal                │
│ - arquivo_pdf: string           │
│ - arquivo_xml: string           │
│ - empresa_id: int               │
│ - data_emissao: datetime        │
│ - created_at: datetime          │
│ - updated_at: datetime          │
├─────────────────────────────────┤
│ + generate_chave_acesso(): str  │
│ + calculate_totals(): void      │
│ + generate_pdf(): string        │
│ + generate_xml(): string        │
│ + send_to_sefaz(): boolean      │
│ + print_danfe(): boolean        │
└─────────────────────────────────┘
```

### 5. ItemNotaFiscal
```
┌─────────────────────────────────┐
│        ItemNotaFiscal           │
├─────────────────────────────────┤
│ - id: int                       │
│ - numero_item: int              │
│ - quantidade: decimal           │
│ - preco_unitario: decimal       │
│ - valor_total: decimal          │
│ - nota_fiscal_id: int           │
│ - produto_id: int               │
│ - created_at: datetime          │
├─────────────────────────────────┤
│ + calculate_total(): decimal    │
│ + validate_quantity(): boolean  │
│ + get_product_info(): dict      │
└─────────────────────────────────┘
```

## Relacionamentos

### 1. User ←→ Sistema
- **Cardinalidade**: 1:N
- **Descrição**: Um usuário pode acessar o sistema e gerenciar múltiplas operações

### 2. Empresa ←→ NotaFiscal
- **Cardinalidade**: 1:N
- **Descrição**: Uma empresa pode emitir múltiplas notas fiscais

```
Empresa ||--o{ NotaFiscal : emite
```

### 3. NotaFiscal ←→ ItemNotaFiscal
- **Cardinalidade**: 1:N
- **Descrição**: Uma nota fiscal pode ter múltiplos itens

```
NotaFiscal ||--o{ ItemNotaFiscal : contém
```

### 4. Produto ←→ ItemNotaFiscal
- **Cardinalidade**: 1:N
- **Descrição**: Um produto pode estar em múltiplos itens de notas fiscais

```
Produto ||--o{ ItemNotaFiscal : referencia
```

## Diagrama de Relacionamentos Completo

```
┌─────────────┐    ┌─────────────────┐    ┌─────────────────┐
│    User     │    │    Empresa      │    │   NotaFiscal    │
│             │    │                 │    │                 │
│ - id        │    │ - id            │    │ - id            │
│ - username  │    │ - nome          │    │ - numero        │
│ - email     │    │ - cnpj          │    │ - chave_acesso  │
│ - password  │    │ - endereco      │    │ - status        │
└─────────────┘    └─────────────────┘    └─────────────────┘
                            │                       │
                            │ 1:N                   │ 1:N
                            │                       │
                            ▼                       ▼
                   ┌─────────────────┐    ┌─────────────────┐
                   │   NotaFiscal    │    │ ItemNotaFiscal  │
                   │                 │    │                 │
                   │ - empresa_id    │    │ - nota_fiscal_id│
                   │ - cliente_nome  │    │ - produto_id    │
                   │ - total         │    │ - quantidade    │
                   └─────────────────┘    └─────────────────┘
                                                   │
                                                   │ N:1
                                                   │
                                                   ▼
                                          ┌─────────────────┐
                                          │    Produto      │
                                          │                 │
                                          │ - id            │
                                          │ - codigo        │
                                          │ - descricao     │
                                          │ - preco_unitario│
                                          └─────────────────┘
```

## Padrões de Design Utilizados

### 1. Repository Pattern
- **Localização**: `services/` (Backend)
- **Descrição**: Abstração do acesso aos dados

### 2. Service Layer Pattern
- **Localização**: `services/` (Backend)
- **Descrição**: Lógica de negócio separada dos controllers

### 3. DTO Pattern (Data Transfer Object)
- **Localização**: `schemas/` (Backend)
- **Descrição**: Schemas Pydantic para validação e serialização

### 4. Context Pattern
- **Localização**: `contexts/` (Frontend)
- **Descrição**: Gerenciamento de estado global (Auth)

### 5. Hook Pattern
- **Localização**: `hooks/` (Frontend)
- **Descrição**: Lógica reutilizável em componentes React

## Fluxo de Dados

### 1. Autenticação
```
User Input → AuthContext → AuthAPI → AuthService → Database → JWT Token
```

### 2. CRUD Operations
```
Component → Hook → API Service → Backend Route → Service Layer → Database
```

### 3. Geração de NFC-e
```
Form → NotaFiscalService → PDF/XML Generator → File System → Response
```

---

**Desenvolvido com ❤️ para a Padaria Quero Mais**
