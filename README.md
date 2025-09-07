# Sistema de Nota Fiscal - Padaria Quero Mais

## 🚀 Nova Versão Moderna

Este projeto foi modernizado com as seguintes tecnologias:

### 🏗️ Arquitetura
- **Backend**: FastAPI (Python) com Pydantic para validação
- **Frontend**: React + Tailwind CSS
- **Banco de Dados**: PostgreSQL com SQLAlchemy
- **API**: REST API moderna
- **Deploy**: Docker + Docker Compose

### 📊 Modelagem
- **UML**: Diagramas de classes e sequência
- **ERD**: Diagrama entidade-relacionamento
- **Documentação**: Swagger/OpenAPI

### 🎨 Interface Moderna
- Design responsivo e intuitivo
- Tema escuro/claro
- Animações suaves
- Dashboard interativo
- Gráficos e relatórios

## 🛠️ Instalação e Execução

### Pré-requisitos
- Docker e Docker Compose
- Node.js 18+ (para desenvolvimento)
- Python 3.11+ (para desenvolvimento)

### Execução Rápida
```bash
# Clonar o repositório
git clone <url-do-repositorio>
cd Projeto-Nota-Fiscal-main

# Executar com Docker
docker-compose up -d

# Acessar o sistema
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# Documentação API: http://localhost:8000/docs
```

### Desenvolvimento Local
```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## 📁 Estrutura do Projeto

```
├── backend/                 # API FastAPI
│   ├── app/
│   │   ├── models/         # Modelos SQLAlchemy
│   │   ├── schemas/        # Schemas Pydantic
│   │   ├── routes/         # Rotas da API
│   │   ├── services/       # Lógica de negócio
│   │   └── utils/          # Utilitários
│   ├── alembic/            # Migrações do banco
│   └── requirements.txt
├── frontend/               # Aplicação React
│   ├── src/
│   │   ├── components/     # Componentes React
│   │   ├── pages/          # Páginas
│   │   ├── hooks/          # Custom hooks
│   │   ├── services/       # Serviços API
│   │   └── styles/         # Estilos Tailwind
│   └── package.json
├── docs/                   # Documentação
│   ├── uml/               # Diagramas UML
│   └── erd/               # Diagramas ERD
├── docker-compose.yml      # Configuração Docker
└── README.md
```

## 🔧 Funcionalidades

### ✅ Implementadas
- [x] Sistema de autenticação JWT
- [x] CRUD completo de empresas
- [x] CRUD completo de produtos
- [x] Geração de NFC-e
- [x] Histórico de notas fiscais
- [x] Dashboard com métricas
- [x] Relatórios em PDF
- [x] API REST documentada
- [x] Interface responsiva

### 🚧 Em Desenvolvimento
- [ ] Integração com SEFAZ
- [ ] Certificado digital
- [ ] Backup automático
- [ ] Notificações em tempo real
- [ ] Módulo de vendas
- [ ] Controle de estoque

## 📚 Documentação

- [API Documentation](http://localhost:8000/docs)
- [Diagramas UML](docs/uml/)
- [Diagramas ERD](docs/erd/)
- [Guia de Desenvolvimento](docs/DEVELOPMENT.md)

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 📞 Suporte

Para suporte, envie um email para suporte@padariaqueromais.com ou abra uma issue no GitHub.

---

**Desenvolvido com ❤️ para a Padaria Quero Mais** 