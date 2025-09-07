# 🥖 Sistema de Nota Fiscal Melhorado - Padaria Quero Mais

## 📋 Visão Geral

Sistema modernizado de gestão fiscal para padarias, desenvolvido em Python com interface Tkinter. O sistema permite gerenciar produtos, emitir notas fiscais eletrônicas (NFC-e) e cupons fiscais eletrônicos (CF-e) conforme a legislação brasileira.

## ✨ Principais Melhorias Implementadas

### 🎨 Interface Moderna
- **Login elegante** com design moderno e responsivo
- **Dashboard interativo** com estatísticas em tempo real
- **Navegação por abas** intuitiva e organizada
- **Barra de título personalizada** com informações do usuário
- **Cores e tipografia** modernas seguindo padrões de UX

### 📊 Funcionalidades Principais

#### 🏢 Gestão da Empresa
- Cadastro completo de dados da empresa
- Validação automática de CNPJ
- Formatação automática de campos

#### 📦 Gestão de Produtos
- Cadastro de produtos com código, nome, preço e descrição
- Listagem organizada em tabela
- Edição e exclusão de produtos (funcionalidades preparadas)

#### 📄 Nota Fiscal Eletrônica (NFC-e)
- Geração de NFC-e conforme modelo 65 (SEFAZ)
- Dados do cliente opcionais
- Cálculo automático de impostos (ICMS 18%)
- Geração de DANFE em PDF
- Geração de XML conforme legislação

#### 🎫 Cupom Fiscal Eletrônico (CF-e)
- Geração de CF-e conforme modelo 66 (SEFAZ)
- Interface simplificada para vendas rápidas
- Geração de DANFE e XML

#### 📋 Histórico e Relatórios
- Visualização de todos os documentos emitidos
- Relatórios de vendas, produtos e fiscal (preparados)
- Funcionalidades de impressão e exclusão (preparadas)

## 🚀 Como Executar

### 🐳 Execução com Docker (Recomendado)

#### Pré-requisitos
- Docker Desktop instalado
- Docker Compose

#### Execução
```bash
# Iniciar o sistema
iniciar-docker.bat

# Parar o sistema
parar-docker.bat
```

### 💻 Execução Local

#### Pré-requisitos
- Python 3.7 ou superior
- Bibliotecas Python (instaladas automaticamente)

#### Execução
```bash
python sistema_nota_fiscal_melhorado.py
```

### 🔑 Credenciais de Acesso
- **Usuário:** admin
- **Senha:** admin123

## 📁 Estrutura de Arquivos

```
Projeto-Nota-Fiscal-main/
├── sistema_nota_fiscal_melhorado.py  # Sistema principal
├── dados_sistema.json                # Dados salvos
├── pdfs/                            # DANFEs gerados
├── xmls/                            # XMLs gerados
├── Dockerfile                       # Configuração Docker
├── docker-compose.yml               # Orquestração Docker
├── requirements.txt                 # Dependências Python
├── iniciar-docker.bat               # Script de inicialização Docker
├── parar-docker.bat                 # Script para parar Docker
├── nginx.conf                       # Configuração Nginx
├── .dockerignore                    # Arquivos ignorados pelo Docker
└── README_SISTEMA_MELHORADO.md      # Esta documentação
```

## 🔧 Funcionalidades Técnicas

### 📊 Compatibilidade de Dados
- **Compatibilidade retroativa** com dados do sistema anterior
- **Migração automática** de estruturas antigas
- **Preservação de dados** existentes

### 🏛️ Conformidade Fiscal
- **NFC-e Modelo 65** conforme SEFAZ
- **CF-e Modelo 66** conforme SEFAZ
- **XML estruturado** seguindo padrões oficiais
- **DANFE profissional** com layout adequado

### 💾 Persistência de Dados
- **Armazenamento JSON** para simplicidade
- **Backup automático** dos dados
- **Carregamento inteligente** com fallbacks

## 🎯 Principais Correções Implementadas

### ✅ Problemas Resolvidos
1. **Erro de indentação** na linha 292
2. **KeyError 'nome'** - compatibilidade com estrutura antiga
3. **Slave index out of bounds** - índices corretos das abas
4. **Navegação não funcional** - botões agora funcionam corretamente

### 🔄 Melhorias de Compatibilidade
- **Detecção automática** de estrutura de dados
- **Fallback inteligente** para campos ausentes
- **Migração transparente** de dados antigos

## 📱 Interface do Usuário

### 🏠 Dashboard
- **Cards informativos** com estatísticas
- **Ações rápidas** para navegação
- **Design responsivo** e moderno

### 📋 Abas Disponíveis
1. **📊 Dashboard** - Visão geral e ações rápidas
2. **🏢 Empresa** - Dados da empresa
3. **📦 Produtos** - Gestão de produtos
4. **📄 Nota Fiscal** - Emissão de NFC-e
5. **🎫 Cupom Fiscal** - Emissão de CF-e
6. **📋 Histórico** - Documentos emitidos
7. **📊 Relatórios** - Análises e relatórios

## 🛠️ Tecnologias Utilizadas

- **Python 3.x** - Linguagem principal
- **Tkinter** - Interface gráfica
- **ReportLab** - Geração de PDFs
- **ElementTree** - Geração de XML
- **JSON** - Persistência de dados
- **PIL/Pillow** - Manipulação de imagens
- **QRCode** - Geração de códigos QR
- **Docker** - Containerização
- **Docker Compose** - Orquestração de containers
- **Nginx** - Servidor web para arquivos

## 🐳 Configuração Docker

### 📦 Containerização
O sistema foi containerizado para facilitar a instalação e execução em qualquer ambiente.

### 🔧 Arquivos Docker
- **Dockerfile** - Configuração da imagem Python com todas as dependências
- **docker-compose.yml** - Orquestração dos serviços (aplicação + nginx)
- **requirements.txt** - Dependências Python específicas
- **nginx.conf** - Configuração do servidor web para servir PDFs/XMLs

### 🚀 Vantagens do Docker
- **Isolamento** - Sistema rodando em ambiente controlado
- **Portabilidade** - Funciona em qualquer sistema com Docker
- **Facilidade** - Instalação e execução simplificadas
- **Consistência** - Mesmo ambiente em desenvolvimento e produção

### 📁 Volumes Docker
- **dados_sistema.json** - Dados da empresa e produtos
- **pdfs/** - DANFEs gerados
- **xmls/** - XMLs dos documentos fiscais

## 📈 Próximos Passos

### 🔮 Funcionalidades Futuras
- [ ] Implementação completa de edição/exclusão de produtos
- [ ] Relatórios detalhados com gráficos
- [ ] Integração com impressoras fiscais
- [ ] Backup automático na nuvem
- [ ] Múltiplos usuários com permissões
- [ ] Integração com sistemas de estoque

### 🎨 Melhorias de Interface
- [ ] Temas personalizáveis
- [ ] Atalhos de teclado
- [ ] Drag & drop para produtos
- [ ] Preview de documentos
- [ ] Notificações em tempo real

## 📞 Suporte

Para dúvidas ou sugestões sobre o sistema, consulte a documentação técnica ou entre em contato com a equipe de desenvolvimento.

---

**Desenvolvido com ❤️ para a Padaria Quero Mais**

*Sistema de Nota Fiscal v2.0 - Interface Moderna e Funcionalidades Avançadas*
