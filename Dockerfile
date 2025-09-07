# Dockerfile para Sistema de Nota Fiscal Melhorado
FROM python:3.11-slim

# Definir diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libc6-dev \
    libffi-dev \
    libssl-dev \
    python3-tk \
    xvfb \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements e instalar dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código da aplicação
COPY sistema_nota_fiscal_melhorado.py .
COPY dados_sistema.json .

# Criar diretórios necessários
RUN mkdir -p pdfs xmls

# Definir variáveis de ambiente
ENV DISPLAY=:99
ENV PYTHONUNBUFFERED=1

# Expor porta (se necessário para futuras funcionalidades web)
EXPOSE 8000

# Comando para executar o sistema
CMD ["python", "sistema_nota_fiscal_melhorado.py"]
