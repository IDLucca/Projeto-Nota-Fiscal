# Diagrama ERD - Sistema de Nota Fiscal

## Esquema do Banco de Dados

### Visão Geral

O banco de dados foi projetado para suportar um sistema completo de nota fiscal com as seguintes entidades principais:

## Entidades

### 1. users (Usuários)
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    is_superuser BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);

-- Índices
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_email ON users(email);
```

### 2. empresas (Empresas)
```sql
CREATE TABLE empresas (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cnpj VARCHAR(18) UNIQUE NOT NULL,
    endereco VARCHAR(500) NOT NULL,
    cidade VARCHAR(100) NOT NULL,
    estado VARCHAR(2) NOT NULL,
    cep VARCHAR(9) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(255),
    inscricao_estadual VARCHAR(20),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);

-- Índices
CREATE INDEX idx_empresas_cnpj ON empresas(cnpj);
CREATE INDEX idx_empresas_nome ON empresas(nome);
```

### 3. produtos (Produtos)
```sql
CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(50) UNIQUE NOT NULL,
    descricao VARCHAR(255) NOT NULL,
    preco_unitario DECIMAL(10,2) NOT NULL,
    unidade VARCHAR(10) DEFAULT 'UN' NOT NULL,
    ncm VARCHAR(8),
    cfop VARCHAR(4) DEFAULT '5102' NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);

-- Índices
CREATE INDEX idx_produtos_codigo ON produtos(codigo);
CREATE INDEX idx_produtos_descricao ON produtos(descricao);
CREATE INDEX idx_produtos_is_active ON produtos(is_active);
```

### 4. notas_fiscais (Notas Fiscais)
```sql
CREATE TABLE notas_fiscais (
    id SERIAL PRIMARY KEY,
    numero INTEGER UNIQUE NOT NULL,
    serie VARCHAR(3) DEFAULT '001' NOT NULL,
    modelo VARCHAR(2) DEFAULT '65' NOT NULL,
    chave_acesso VARCHAR(44) UNIQUE NOT NULL,
    protocolo VARCHAR(15),
    status VARCHAR(20) DEFAULT 'Pendente' NOT NULL,
    cliente_nome VARCHAR(255) NOT NULL,
    cliente_documento VARCHAR(18),
    cliente_endereco VARCHAR(500),
    subtotal DECIMAL(10,2) NOT NULL,
    valor_icms DECIMAL(10,2) DEFAULT 0 NOT NULL,
    valor_pis DECIMAL(10,2) DEFAULT 0 NOT NULL,
    valor_cofins DECIMAL(10,2) DEFAULT 0 NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    arquivo_pdf VARCHAR(500),
    arquivo_xml VARCHAR(500),
    empresa_id INTEGER NOT NULL,
    data_emissao TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE,
    
    FOREIGN KEY (empresa_id) REFERENCES empresas(id)
);

-- Índices
CREATE INDEX idx_notas_fiscais_numero ON notas_fiscais(numero);
CREATE INDEX idx_notas_fiscais_chave_acesso ON notas_fiscais(chave_acesso);
CREATE INDEX idx_notas_fiscais_status ON notas_fiscais(status);
CREATE INDEX idx_notas_fiscais_empresa_id ON notas_fiscais(empresa_id);
CREATE INDEX idx_notas_fiscais_data_emissao ON notas_fiscais(data_emissao);
```

### 5. itens_nota_fiscal (Itens da Nota Fiscal)
```sql
CREATE TABLE itens_nota_fiscal (
    id SERIAL PRIMARY KEY,
    numero_item INTEGER NOT NULL,
    quantidade DECIMAL(10,3) NOT NULL,
    preco_unitario DECIMAL(10,2) NOT NULL,
    valor_total DECIMAL(10,2) NOT NULL,
    nota_fiscal_id INTEGER NOT NULL,
    produto_id INTEGER NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    FOREIGN KEY (nota_fiscal_id) REFERENCES notas_fiscais(id) ON DELETE CASCADE,
    FOREIGN KEY (produto_id) REFERENCES produtos(id)
);

-- Índices
CREATE INDEX idx_itens_nota_fiscal_nota_fiscal_id ON itens_nota_fiscal(nota_fiscal_id);
CREATE INDEX idx_itens_nota_fiscal_produto_id ON itens_nota_fiscal(produto_id);
```

## Diagrama ERD Visual

```
┌─────────────────────────────────────────────────────────────────────┐
│                          users                                      │
├─────────────────────────────────────────────────────────────────────┤
│ PK │ id                    │ SERIAL                                 │
│    │ username              │ VARCHAR(50) UNIQUE NOT NULL           │
│    │ email                 │ VARCHAR(255) UNIQUE NOT NULL          │
│    │ hashed_password       │ VARCHAR(255) NOT NULL                 │
│    │ full_name             │ VARCHAR(255)                          │
│    │ is_active             │ BOOLEAN DEFAULT TRUE                  │
│    │ is_superuser          │ BOOLEAN DEFAULT FALSE                 │
│    │ created_at            │ TIMESTAMP WITH TIME ZONE              │
│    │ updated_at            │ TIMESTAMP WITH TIME ZONE              │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                        empresas                                     │
├─────────────────────────────────────────────────────────────────────┤
│ PK │ id                    │ SERIAL                                 │
│    │ nome                  │ VARCHAR(255) NOT NULL                 │
│    │ cnpj                  │ VARCHAR(18) UNIQUE NOT NULL           │
│    │ endereco              │ VARCHAR(500) NOT NULL                 │
│    │ cidade                │ VARCHAR(100) NOT NULL                 │
│    │ estado                │ VARCHAR(2) NOT NULL                   │
│    │ cep                   │ VARCHAR(9) NOT NULL                   │
│    │ telefone              │ VARCHAR(20)                           │
│    │ email                 │ VARCHAR(255)                          │
│    │ inscricao_estadual    │ VARCHAR(20)                           │
│    │ created_at            │ TIMESTAMP WITH TIME ZONE              │
│    │ updated_at            │ TIMESTAMP WITH TIME ZONE              │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ 1:N
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      notas_fiscais                                  │
├─────────────────────────────────────────────────────────────────────┤
│ PK │ id                    │ SERIAL                                 │
│    │ numero                │ INTEGER UNIQUE NOT NULL               │
│    │ serie                 │ VARCHAR(3) DEFAULT '001'              │
│    │ modelo                │ VARCHAR(2) DEFAULT '65'               │
│    │ chave_acesso          │ VARCHAR(44) UNIQUE NOT NULL           │
│    │ protocolo             │ VARCHAR(15)                           │
│    │ status                │ VARCHAR(20) DEFAULT 'Pendente'        │
│    │ cliente_nome          │ VARCHAR(255) NOT NULL                 │
│    │ cliente_documento     │ VARCHAR(18)                           │
│    │ cliente_endereco      │ VARCHAR(500)                          │
│    │ subtotal              │ DECIMAL(10,2) NOT NULL                │
│    │ valor_icms            │ DECIMAL(10,2) DEFAULT 0               │
│    │ valor_pis             │ DECIMAL(10,2) DEFAULT 0               │
│    │ valor_cofins          │ DECIMAL(10,2) DEFAULT 0               │
│    │ total                 │ DECIMAL(10,2) NOT NULL                │
│    │ arquivo_pdf           │ VARCHAR(500)                          │
│    │ arquivo_xml           │ VARCHAR(500)                          │
│ FK │ empresa_id            │ INTEGER NOT NULL                      │
│    │ data_emissao          │ TIMESTAMP WITH TIME ZONE              │
│    │ created_at            │ TIMESTAMP WITH TIME ZONE              │
│    │ updated_at            │ TIMESTAMP WITH TIME ZONE              │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ 1:N
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   itens_nota_fiscal                                 │
├─────────────────────────────────────────────────────────────────────┤
│ PK │ id                    │ SERIAL                                 │
│    │ numero_item           │ INTEGER NOT NULL                      │
│    │ quantidade            │ DECIMAL(10,3) NOT NULL                │
│    │ preco_unitario        │ DECIMAL(10,2) NOT NULL                │
│    │ valor_total           │ DECIMAL(10,2) NOT NULL                │
│ FK │ nota_fiscal_id        │ INTEGER NOT NULL                      │
│ FK │ produto_id            │ INTEGER NOT NULL                      │
│    │ created_at            │ TIMESTAMP WITH TIME ZONE              │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ N:1
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        produtos                                     │
├─────────────────────────────────────────────────────────────────────┤
│ PK │ id                    │ SERIAL                                 │
│    │ codigo                │ VARCHAR(50) UNIQUE NOT NULL           │
│    │ descricao             │ VARCHAR(255) NOT NULL                 │
│    │ preco_unitario        │ DECIMAL(10,2) NOT NULL                │
│    │ unidade               │ VARCHAR(10) DEFAULT 'UN'              │
│    │ ncm                   │ VARCHAR(8)                            │
│    │ cfop                  │ VARCHAR(4) DEFAULT '5102'             │
│    │ is_active             │ BOOLEAN DEFAULT TRUE                  │
│    │ created_at            │ TIMESTAMP WITH TIME ZONE              │
│    │ updated_at            │ TIMESTAMP WITH TIME ZONE              │
└─────────────────────────────────────────────────────────────────────┘
```

## Relacionamentos Detalhados

### Foreign Keys

1. **notas_fiscais.empresa_id → empresas.id**
   - Tipo: FOREIGN KEY
   - Ação: RESTRICT (não permite deletar empresa com notas fiscais)

2. **itens_nota_fiscal.nota_fiscal_id → notas_fiscais.id**
   - Tipo: FOREIGN KEY
   - Ação: CASCADE (deleta itens quando nota fiscal é deletada)

3. **itens_nota_fiscal.produto_id → produtos.id**
   - Tipo: FOREIGN KEY
   - Ação: RESTRICT (não permite deletar produto usado em notas fiscais)

## Constraints e Validações

### Check Constraints
```sql
-- Validação de preços positivos
ALTER TABLE produtos ADD CONSTRAINT ck_produtos_preco_positivo 
CHECK (preco_unitario > 0);

-- Validação de quantidades positivas
ALTER TABLE itens_nota_fiscal ADD CONSTRAINT ck_itens_quantidade_positiva 
CHECK (quantidade > 0);

-- Validação de valores positivos
ALTER TABLE itens_nota_fiscal ADD CONSTRAINT ck_itens_preco_positivo 
CHECK (preco_unitario > 0);

-- Validação de status válidos
ALTER TABLE notas_fiscais ADD CONSTRAINT ck_notas_status_valido 
CHECK (status IN ('Pendente', 'Concluída', 'Cancelada'));

-- Validação de modelo NFC-e
ALTER TABLE notas_fiscais ADD CONSTRAINT ck_notas_modelo_valido 
CHECK (modelo IN ('65', '55'));  -- 65=NFC-e, 55=NF-e
```

### Unique Constraints
```sql
-- Chave de acesso única
ALTER TABLE notas_fiscais ADD CONSTRAINT uk_notas_chave_acesso 
UNIQUE (chave_acesso);

-- Número de nota fiscal único
ALTER TABLE notas_fiscais ADD CONSTRAINT uk_notas_numero 
UNIQUE (numero);

-- Código de produto único
ALTER TABLE produtos ADD CONSTRAINT uk_produtos_codigo 
UNIQUE (codigo);
```

## Índices para Performance

### Índices Principais
```sql
-- Índices para buscas frequentes
CREATE INDEX idx_notas_fiscais_data_emissao ON notas_fiscais(data_emissao DESC);
CREATE INDEX idx_notas_fiscais_cliente_nome ON notas_fiscais(cliente_nome);
CREATE INDEX idx_notas_fiscais_status ON notas_fiscais(status);

-- Índices compostos
CREATE INDEX idx_notas_fiscais_empresa_data ON notas_fiscais(empresa_id, data_emissao DESC);
CREATE INDEX idx_itens_nota_produto ON itens_nota_fiscal(nota_fiscal_id, produto_id);

-- Índices para texto
CREATE INDEX idx_produtos_descricao_text ON produtos USING gin(to_tsvector('portuguese', descricao));
```

## Views para Relatórios

### 1. View de Vendas por Produto
```sql
CREATE VIEW vw_vendas_produto AS
SELECT 
    p.codigo,
    p.descricao,
    SUM(i.quantidade) as total_vendido,
    SUM(i.valor_total) as total_faturado,
    COUNT(DISTINCT i.nota_fiscal_id) as num_notas
FROM produtos p
JOIN itens_nota_fiscal i ON p.id = i.produto_id
JOIN notas_fiscais nf ON i.nota_fiscal_id = nf.id
WHERE nf.status = 'Concluída'
GROUP BY p.id, p.codigo, p.descricao;
```

### 2. View de Vendas por Período
```sql
CREATE VIEW vw_vendas_periodo AS
SELECT 
    DATE(nf.data_emissao) as data_venda,
    COUNT(*) as num_notas,
    SUM(nf.total) as total_vendas,
    AVG(nf.total) as ticket_medio
FROM notas_fiscais nf
WHERE nf.status = 'Concluída'
GROUP BY DATE(nf.data_emissao)
ORDER BY data_venda DESC;
```

### 3. View de Dashboard
```sql
CREATE VIEW vw_dashboard AS
SELECT 
    (SELECT COUNT(*) FROM notas_fiscais WHERE status = 'Concluída') as total_notas,
    (SELECT COUNT(*) FROM notas_fiscais WHERE status = 'Pendente') as notas_pendentes,
    (SELECT COUNT(*) FROM produtos WHERE is_active = true) as total_produtos,
    (SELECT SUM(total) FROM notas_fiscais WHERE status = 'Concluída') as faturamento_total,
    (SELECT SUM(total) FROM notas_fiscais 
     WHERE status = 'Concluída' 
     AND data_emissao >= CURRENT_DATE) as faturamento_hoje,
    (SELECT SUM(total) FROM notas_fiscais 
     WHERE status = 'Concluída' 
     AND data_emissao >= DATE_TRUNC('month', CURRENT_DATE)) as faturamento_mes;
```

## Triggers para Auditoria

### 1. Trigger para Updated_at
```sql
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Aplicar a todas as tabelas com updated_at
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_empresas_updated_at BEFORE UPDATE ON empresas
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_produtos_updated_at BEFORE UPDATE ON produtos
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_notas_fiscais_updated_at BEFORE UPDATE ON notas_fiscais
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

### 2. Trigger para Cálculo de Totais
```sql
CREATE OR REPLACE FUNCTION calculate_nota_fiscal_totals()
RETURNS TRIGGER AS $$
BEGIN
    -- Recalcular totais da nota fiscal quando item é inserido/atualizado/deletado
    UPDATE notas_fiscais 
    SET 
        subtotal = (
            SELECT COALESCE(SUM(valor_total), 0) 
            FROM itens_nota_fiscal 
            WHERE nota_fiscal_id = COALESCE(NEW.nota_fiscal_id, OLD.nota_fiscal_id)
        ),
        total = (
            SELECT COALESCE(SUM(valor_total), 0) 
            FROM itens_nota_fiscal 
            WHERE nota_fiscal_id = COALESCE(NEW.nota_fiscal_id, OLD.nota_fiscal_id)
        )
    WHERE id = COALESCE(NEW.nota_fiscal_id, OLD.nota_fiscal_id);
    
    RETURN COALESCE(NEW, OLD);
END;
$$ language 'plpgsql';

CREATE TRIGGER trigger_calculate_totals 
    AFTER INSERT OR UPDATE OR DELETE ON itens_nota_fiscal
    FOR EACH ROW EXECUTE FUNCTION calculate_nota_fiscal_totals();
```

## Stored Procedures

### 1. Gerar Próximo Número de NF
```sql
CREATE OR REPLACE FUNCTION get_next_nota_numero(empresa_id_param INTEGER)
RETURNS INTEGER AS $$
DECLARE
    next_numero INTEGER;
BEGIN
    SELECT COALESCE(MAX(numero), 0) + 1 
    INTO next_numero
    FROM notas_fiscais nf
    JOIN empresas e ON nf.empresa_id = e.id
    WHERE e.id = empresa_id_param;
    
    RETURN next_numero;
END;
$$ language 'plpgsql';
```

### 2. Relatório de Vendas
```sql
CREATE OR REPLACE FUNCTION relatorio_vendas(
    data_inicio DATE,
    data_fim DATE,
    empresa_id_param INTEGER DEFAULT NULL
)
RETURNS TABLE (
    produto_codigo VARCHAR,
    produto_descricao VARCHAR,
    quantidade_vendida DECIMAL,
    valor_total DECIMAL,
    num_vendas INTEGER
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        p.codigo,
        p.descricao,
        SUM(i.quantidade) as quantidade_vendida,
        SUM(i.valor_total) as valor_total,
        COUNT(DISTINCT i.nota_fiscal_id)::INTEGER as num_vendas
    FROM produtos p
    JOIN itens_nota_fiscal i ON p.id = i.produto_id
    JOIN notas_fiscais nf ON i.nota_fiscal_id = nf.id
    WHERE nf.status = 'Concluída'
      AND DATE(nf.data_emissao) BETWEEN data_inicio AND data_fim
      AND (empresa_id_param IS NULL OR nf.empresa_id = empresa_id_param)
    GROUP BY p.id, p.codigo, p.descricao
    ORDER BY valor_total DESC;
END;
$$ language 'plpgsql';
```

## Backup e Manutenção

### Scripts de Backup
```sql
-- Backup completo
pg_dump -h localhost -U nf_user -d nf_system > backup_completo.sql

-- Backup apenas dados
pg_dump -h localhost -U nf_user -d nf_system --data-only > backup_dados.sql

-- Backup apenas estrutura
pg_dump -h localhost -U nf_user -d nf_system --schema-only > backup_estrutura.sql
```

### Limpeza de Dados Antigos
```sql
-- Limpar logs antigos (mais de 1 ano)
DELETE FROM audit_logs WHERE created_at < NOW() - INTERVAL '1 year';

-- Arquivar notas fiscais antigas (mais de 5 anos)
CREATE TABLE notas_fiscais_arquivo AS 
SELECT * FROM notas_fiscais 
WHERE data_emissao < NOW() - INTERVAL '5 years';
```

---

**Desenvolvido com ❤️ para a Padaria Quero Mais**
