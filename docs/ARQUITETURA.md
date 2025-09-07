# Arquitetura do Sistema de Nota Fiscal

## Visão Geral

O sistema foi modernizado com uma arquitetura de microserviços usando as seguintes tecnologias:

### 🏗️ Stack Tecnológica

#### Backend
- **FastAPI** - Framework web moderno e rápido para Python
- **SQLAlchemy** - ORM para banco de dados
- **PostgreSQL** - Banco de dados relacional robusto
- **Pydantic** - Validação de dados e serialização
- **JWT** - Autenticação segura
- **Alembic** - Migrações de banco de dados

#### Frontend
- **React 18** - Biblioteca JavaScript para interfaces
- **Tailwind CSS** - Framework CSS utilitário
- **React Router** - Roteamento da aplicação
- **React Query** - Gerenciamento de estado e cache
- **Axios** - Cliente HTTP
- **Heroicons** - Ícones modernos

#### Infraestrutura
- **Docker** - Containerização
- **Docker Compose** - Orquestração de containers
- **Nginx** - Proxy reverso (opcional)

## 📊 Diagrama de Arquitetura

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   Database      │
│   React         │◄──►│   FastAPI       │◄──►│   PostgreSQL    │
│   (Port 3000)   │    │   (Port 8000)   │    │   (Port 5432)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Nginx         │    │   Uploads       │    │   Volumes       │
│   (Port 80/443) │    │   PDFs/XMLs     │    │   Persistent    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🗂️ Estrutura de Diretórios

```
Projeto-Nota-Fiscal-main/
├── backend/                    # API FastAPI
│   ├── app/
│   │   ├── models/            # Modelos SQLAlchemy
│   │   ├── schemas/           # Schemas Pydantic
│   │   ├── routes/            # Rotas da API
│   │   ├── services/          # Lógica de negócio
│   │   ├── utils/             # Utilitários
│   │   ├── config.py          # Configurações
│   │   └── database.py        # Configuração do banco
│   ├── alembic/               # Migrações
│   ├── requirements.txt       # Dependências Python
│   ├── Dockerfile            # Container do backend
│   └── main.py               # Aplicação principal
├── frontend/                  # Aplicação React
│   ├── src/
│   │   ├── components/        # Componentes React
│   │   ├── pages/            # Páginas
│   │   ├── contexts/         # Contextos (Auth)
│   │   ├── services/         # Serviços API
│   │   ├── hooks/            # Custom hooks
│   │   ├── styles/           # Estilos
│   │   ├── App.js            # Componente principal
│   │   └── index.js          # Ponto de entrada
│   ├── public/               # Arquivos públicos
│   ├── package.json          # Dependências Node.js
│   ├── tailwind.config.js    # Configuração Tailwind
│   └── Dockerfile           # Container do frontend
├── docs/                     # Documentação
├── docker-compose.yml        # Orquestração Docker
├── start-system.bat          # Script de inicialização
└── README.md                 # Documentação principal
```

## 🔐 Autenticação e Segurança

### JWT (JSON Web Tokens)
- **Algoritmo**: HS256
- **Expiração**: 30 minutos
- **Refresh**: Implementado no frontend
- **Armazenamento**: LocalStorage (com interceptor para renovação)

### Validação de Dados
- **Pydantic**: Validação automática de schemas
- **SQLAlchemy**: Validação no nível do banco
- **Frontend**: Validação em tempo real

## 📊 Banco de Dados

### Modelos Principais

#### User
- Autenticação e autorização
- Perfis de usuário
- Controle de acesso

#### Empresa
- Dados da empresa emissora
- Configurações fiscais
- Informações de contato

#### Produto
- Catálogo de produtos
- Preços e códigos
- Classificação fiscal (NCM, CFOP)

#### NotaFiscal
- Cabeçalho da nota fiscal
- Dados do cliente
- Totais e impostos

#### ItemNotaFiscal
- Itens da nota fiscal
- Quantidades e valores
- Relacionamento com produtos

## 🚀 Deploy e Infraestrutura

### Docker Compose
```yaml
services:
  postgres:    # Banco de dados
  backend:     # API FastAPI
  frontend:    # Aplicação React
  nginx:       # Proxy reverso (opcional)
```

### Volumes Persistentes
- **postgres_data**: Dados do banco
- **uploads**: Arquivos enviados
- **pdfs**: PDFs gerados
- **xmls**: XMLs das notas fiscais

### Portas
- **3000**: Frontend React
- **8000**: Backend FastAPI
- **5432**: PostgreSQL
- **80/443**: Nginx (produção)

## 🔄 Fluxo de Dados

### 1. Autenticação
```
Frontend → Login → Backend → JWT → Frontend (LocalStorage)
```

### 2. CRUD de Dados
```
Frontend → API → Backend → Database → Response → Frontend
```

### 3. Geração de NFC-e
```
Frontend → API → Backend → PDF/XML → Storage → Response
```

## 📈 Monitoramento e Logs

### Logs
- **Backend**: Logs estruturados com FastAPI
- **Frontend**: Console logs e error boundaries
- **Docker**: Logs de containers

### Métricas
- **Performance**: Tempo de resposta da API
- **Uso**: Número de notas fiscais geradas
- **Erros**: Taxa de erro e tipos de erro

## 🔧 Configuração e Variáveis de Ambiente

### Backend (.env)
```env
DATABASE_URL=postgresql://user:password@localhost/nf_system
SECRET_KEY=your-secret-key
DEBUG=true
```

### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:8000
```

## 🚀 Próximos Passos

### Melhorias Planejadas
1. **Integração SEFAZ**: Protocolo real de autorização
2. **Certificado Digital**: Assinatura de XMLs
3. **Backup Automático**: Rotina de backup
4. **Notificações**: Sistema de alertas
5. **Relatórios**: Dashboards avançados
6. **Mobile**: Aplicação mobile nativa

### Escalabilidade
- **Load Balancer**: Distribuição de carga
- **Cache**: Redis para performance
- **CDN**: Distribuição de arquivos estáticos
- **Microserviços**: Separação por domínio

---

**Desenvolvido com ❤️ para a Padaria Quero Mais**
