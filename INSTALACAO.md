# Guia de Instalação - Sistema de Nota Fiscal

## 🚀 Instalação Rápida

### Pré-requisitos

1. **Docker Desktop** (Windows/Mac) ou **Docker Engine** (Linux)
   - [Download Docker Desktop](https://www.docker.com/products/docker-desktop)
   - Versão mínima: 20.10+

2. **Docker Compose**
   - Incluído no Docker Desktop
   - Versão mínima: 2.0+

### Instalação Automática (Recomendado)

1. **Clone o repositório**
   ```bash
   git clone <url-do-repositorio>
   cd Projeto-Nota-Fiscal-main
   ```

2. **Execute o script de inicialização**
   ```bash
   # Windows
   start-system.bat
   
   # Linux/Mac
   chmod +x start-system.sh
   ./start-system.sh
   ```

3. **Acesse o sistema**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Documentação API: http://localhost:8000/docs

### Credenciais de Demonstração
- **Usuário**: admin1
- **Senha**: admin123

## 🔧 Instalação Manual

### 1. Configurar Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp .env.example .env
# Editar .env com suas configurações

# Executar migrações
alembic upgrade head

# Iniciar servidor
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Configurar Frontend

```bash
cd frontend

# Instalar dependências
npm install

# Configurar variáveis de ambiente
cp .env.example .env
# Editar .env com URL da API

# Iniciar servidor de desenvolvimento
npm start
```

### 3. Configurar Banco de Dados

```bash
# Instalar PostgreSQL
# Windows: https://www.postgresql.org/download/windows/
# Linux: sudo apt-get install postgresql
# Mac: brew install postgresql

# Criar banco de dados
createdb nf_system

# Configurar usuário (opcional)
psql -d nf_system -c "CREATE USER nf_user WITH PASSWORD 'nf_password';"
psql -d nf_system -c "GRANT ALL PRIVILEGES ON DATABASE nf_system TO nf_user;"
```

## 🐳 Usando Docker

### Comandos Úteis

```bash
# Iniciar todos os serviços
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar serviços
docker-compose down

# Reconstruir containers
docker-compose up --build -d

# Acessar container
docker-compose exec backend bash
docker-compose exec frontend sh
docker-compose exec postgres psql -U nf_user -d nf_system
```

### Volumes e Dados

```bash
# Backup do banco
docker-compose exec postgres pg_dump -U nf_user nf_system > backup.sql

# Restaurar backup
docker-compose exec -T postgres psql -U nf_user nf_system < backup.sql

# Ver volumes
docker volume ls

# Limpar volumes (CUIDADO: apaga todos os dados)
docker-compose down -v
```

## 🔧 Configuração Avançada

### Variáveis de Ambiente

#### Backend (.env)
```env
# Banco de dados
DATABASE_URL=postgresql://nf_user:nf_password@localhost:5432/nf_system

# Segurança
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Aplicação
APP_NAME=Sistema de Nota Fiscal - Padaria Quero Mais
APP_VERSION=2.0.0
DEBUG=true

# Arquivos
UPLOAD_DIR=uploads
PDF_DIR=pdfs
XML_DIR=xmls
```

#### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_VERSION=2.0.0
```

### Configuração de Produção

1. **Alterar configurações de segurança**
   ```env
   DEBUG=false
   SECRET_KEY=your-production-secret-key
   ```

2. **Configurar HTTPS**
   ```yaml
   # docker-compose.prod.yml
   nginx:
     ports:
       - "443:443"
     volumes:
       - ./ssl:/etc/nginx/ssl
   ```

3. **Configurar backup automático**
   ```bash
   # Criar script de backup
   #!/bin/bash
   docker-compose exec postgres pg_dump -U nf_user nf_system > backup_$(date +%Y%m%d_%H%M%S).sql
   ```

## 🚨 Solução de Problemas

### Problemas Comuns

#### 1. Porta já em uso
```bash
# Verificar portas em uso
netstat -ano | findstr :3000
netstat -ano | findstr :8000
netstat -ano | findstr :5432

# Parar processo
taskkill /PID <PID> /F
```

#### 2. Docker não inicia
```bash
# Reiniciar Docker Desktop
# Verificar recursos alocados (mínimo 4GB RAM)

# Limpar cache
docker system prune -a
```

#### 3. Erro de conexão com banco
```bash
# Verificar se PostgreSQL está rodando
docker-compose ps

# Ver logs do PostgreSQL
docker-compose logs postgres

# Recriar container
docker-compose down
docker-compose up -d postgres
```

#### 4. Erro de build do frontend
```bash
# Limpar cache do npm
npm cache clean --force

# Deletar node_modules
rm -rf node_modules package-lock.json
npm install
```

### Logs e Debug

```bash
# Ver logs em tempo real
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres

# Acessar container para debug
docker-compose exec backend bash
docker-compose exec frontend sh
```

## 📞 Suporte

### Informações Úteis
- **Versão**: 2.0.0
- **Última atualização**: Dezembro 2024
- **Compatibilidade**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Contato
- **Email**: suporte@padariaqueromais.com
- **GitHub**: Abrir issue no repositório
- **Documentação**: http://localhost:8000/docs (quando rodando)

### Recursos Adicionais
- [Documentação FastAPI](https://fastapi.tiangolo.com/)
- [Documentação React](https://reactjs.org/docs/)
- [Documentação Docker](https://docs.docker.com/)
- [Documentação PostgreSQL](https://www.postgresql.org/docs/)

---

**Desenvolvido com ❤️ para a Padaria Quero Mais**
