import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import json
import os
from datetime import datetime
# Removido win32print e win32api para compatibilidade com Docker
# import win32print
# import win32api
import tempfile
import subprocess
import sys
import ctypes
import xml.etree.ElementTree as ET
from xml.dom import minidom
import hashlib
import base64
import uuid
import re
from decimal import Decimal, ROUND_HALF_UP
import qrcode
from PIL import Image as PILImage, ImageTk
import threading
import time

class SistemaNotaFiscalMelhorado:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Nota Fiscal - Padaria Quero Mais")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Configurar ícone e estilo
        self.configurar_estilo()
        
        # Dados do sistema
        self.dados_empresa = {
            "nome": "",
            "cnpj": "",
            "endereco": "",
            "cidade": "",
            "cep": "",
            "telefone": "",
            "email": "",
            "inscricao_estadual": ""
        }
        
        self.produtos = []
        self.notas_fiscais = []
        self.usuario_atual = None
        
        # Carregar dados
        self.carregar_dados()
        
        # Criar interface de login
        self.criar_tela_login()
    
    def configurar_estilo(self):
        """Configura o estilo visual do sistema"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar cores
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Segoe UI', 10))
        style.configure('TButton', font=('Segoe UI', 10, 'bold'))
        style.configure('Header.TLabel', font=('Segoe UI', 16, 'bold'), foreground='#2c3e50')
        style.configure('Title.TLabel', font=('Segoe UI', 20, 'bold'), foreground='#34495e')
        
        # Configurar notebook
        style.configure('TNotebook', background='#f0f0f0')
        style.configure('TNotebook.Tab', padding=[20, 10], font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', '#3498db'), ('active', '#5dade2')])
    
    def criar_tela_login(self):
        """Cria uma tela de login moderna"""
        # Limpar janela
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Configurar janela
        self.root.geometry("1000x600")
        self.root.configure(bg='#ecf0f1')
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#ecf0f1')
        main_frame.pack(fill='both', expand=True, padx=50, pady=50)
        
        # Logo e título
        logo_frame = tk.Frame(main_frame, bg='#ecf0f1')
        logo_frame.pack(pady=(0, 40))
        
        # Título principal
        titulo = tk.Label(logo_frame, text="🥖 PADARIA QUERO MAIS", 
                         font=('Segoe UI', 28, 'bold'), 
                         bg='#ecf0f1', fg='#2c3e50')
        titulo.pack()
        
        subtitulo = tk.Label(logo_frame, text="Sistema de Nota Fiscal", 
                           font=('Segoe UI', 16), 
                           bg='#ecf0f1', fg='#7f8c8d')
        subtitulo.pack()
        
        # Card de login
        card_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        card_frame.pack(pady=20, padx=100, fill='x')
        
        # Título do card
        card_titulo = tk.Label(card_frame, text="🔐 Login do Sistema", 
                              font=('Segoe UI', 18, 'bold'), 
                              bg='white', fg='#2c3e50')
        card_titulo.pack(pady=30)
        
        # Frame para campos
        campos_frame = tk.Frame(card_frame, bg='white')
        campos_frame.pack(pady=20, padx=50, fill='x')
        
        # Campo usuário
        tk.Label(campos_frame, text="👤 Usuário:", 
                font=('Segoe UI', 12, 'bold'), 
                bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 5))
        
        self.entry_usuario = tk.Entry(campos_frame, font=('Segoe UI', 12), 
                                     relief='solid', bd=1, bg='#f8f9fa')
        self.entry_usuario.pack(fill='x', pady=(0, 20))
        self.entry_usuario.insert(0, "admin")
        
        # Campo senha
        tk.Label(campos_frame, text="🔒 Senha:", 
                font=('Segoe UI', 12, 'bold'), 
                bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 5))
        
        self.entry_senha = tk.Entry(campos_frame, font=('Segoe UI', 12), 
                                   relief='solid', bd=1, bg='#f8f9fa', show="*")
        self.entry_senha.pack(fill='x', pady=(0, 30))
        self.entry_senha.insert(0, "admin123")
        
        # Botão de login
        btn_login = tk.Button(card_frame, text="🚀 Entrar no Sistema", 
                             font=('Segoe UI', 14, 'bold'),
                             bg='#3498db', fg='white', relief='flat',
                             command=self.fazer_login, cursor='hand2')
        btn_login.pack(pady=(0, 30), padx=50, fill='x')
        
        # Informações de credenciais
        info_frame = tk.Frame(main_frame, bg='#ecf0f1')
        info_frame.pack(pady=20)
        
        tk.Label(info_frame, text="💡 Credenciais de teste: admin / admin123", 
                font=('Segoe UI', 10), 
                bg='#ecf0f1', fg='#7f8c8d').pack()
        
        # Bind Enter key
        self.root.bind('<Return>', lambda event: self.fazer_login())
        self.entry_usuario.focus()
    
    def fazer_login(self):
        """Realiza o login do usuário"""
        usuario = self.entry_usuario.get().strip()
        senha = self.entry_senha.get().strip()
        
        # Credenciais válidas
        if usuario == "admin" and senha == "admin123":
            self.usuario_atual = usuario
            messagebox.showinfo("✅ Sucesso", "Login realizado com sucesso!")
            self.criar_interface_principal()
        else:
            messagebox.showerror("❌ Erro", "Usuário ou senha incorretos!")
            self.entry_senha.delete(0, tk.END)
            self.entry_senha.focus()
    
    def criar_interface_principal(self):
        """Cria a interface principal do sistema"""
        # Limpar janela
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Configurar janela principal
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Barra de título personalizada
        self.criar_barra_titulo()
        
        # Notebook principal
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Criar abas
        self.criar_aba_dashboard()
        self.criar_aba_empresa()
        self.criar_aba_produtos()
        self.criar_aba_nota_fiscal()
        self.criar_aba_cupom_fiscal()
        self.criar_aba_historico()
        self.criar_aba_relatorios()
    
    def criar_barra_titulo(self):
        """Cria uma barra de título personalizada"""
        barra_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        barra_frame.pack(fill='x')
        barra_frame.pack_propagate(False)
        
        # Logo e título
        titulo_frame = tk.Frame(barra_frame, bg='#2c3e50')
        titulo_frame.pack(side='left', padx=20, pady=15)
        
        tk.Label(titulo_frame, text="🥖 Padaria Quero Mais", 
                font=('Segoe UI', 16, 'bold'), 
                bg='#2c3e50', fg='white').pack(side='left')
        
        # Informações do usuário
        user_frame = tk.Frame(barra_frame, bg='#2c3e50')
        user_frame.pack(side='right', padx=20, pady=15)
        
        tk.Label(user_frame, text=f"👤 {self.usuario_atual}", 
                font=('Segoe UI', 12), 
                bg='#2c3e50', fg='white').pack(side='left', padx=(0, 10))
        
        btn_logout = tk.Button(user_frame, text="🚪 Sair", 
                              font=('Segoe UI', 10, 'bold'),
                              bg='#e74c3c', fg='white', relief='flat',
                              command=self.fazer_logout, cursor='hand2')
        btn_logout.pack(side='left')
    
    def criar_aba_dashboard(self):
        """Cria a aba do dashboard"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📊 Dashboard")
        
        # Título
        tk.Label(frame, text="📊 Dashboard - Visão Geral", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Cards de estatísticas
        stats_frame = tk.Frame(frame, bg='#f0f0f0')
        stats_frame.pack(pady=20, padx=20, fill='x')
        
        # Card 1 - Total de Produtos
        card1 = tk.Frame(stats_frame, bg='white', relief='raised', bd=2)
        card1.pack(side='left', padx=10, fill='both', expand=True)
        
        tk.Label(card1, text="📦", font=('Segoe UI', 30), 
                bg='white', fg='#3498db').pack(pady=(20, 5))
        tk.Label(card1, text=f"{len(self.produtos)}", 
                font=('Segoe UI', 24, 'bold'), 
                bg='white', fg='#2c3e50').pack()
        tk.Label(card1, text="Produtos Cadastrados", 
                font=('Segoe UI', 12), 
                bg='white', fg='#7f8c8d').pack(pady=(0, 20))
        
        # Card 2 - Total de Notas Fiscais
        card2 = tk.Frame(stats_frame, bg='white', relief='raised', bd=2)
        card2.pack(side='left', padx=10, fill='both', expand=True)
        
        tk.Label(card2, text="📄", font=('Segoe UI', 30), 
                bg='white', fg='#e74c3c').pack(pady=(20, 5))
        tk.Label(card2, text=f"{len(self.notas_fiscais)}", 
                font=('Segoe UI', 24, 'bold'), 
                bg='white', fg='#2c3e50').pack()
        tk.Label(card2, text="Notas Fiscais Emitidas", 
                font=('Segoe UI', 12), 
                bg='white', fg='#7f8c8d').pack(pady=(0, 20))
        
        # Card 3 - Faturamento Total
        faturamento_total = sum(nf.get('total', 0) for nf in self.notas_fiscais)
        card3 = tk.Frame(stats_frame, bg='white', relief='raised', bd=2)
        card3.pack(side='left', padx=10, fill='both', expand=True)
        
        tk.Label(card3, text="💰", font=('Segoe UI', 30), 
                bg='white', fg='#27ae60').pack(pady=(20, 5))
        tk.Label(card3, text=f"R$ {faturamento_total:.2f}".replace('.', ','), 
                font=('Segoe UI', 24, 'bold'), 
                bg='white', fg='#2c3e50').pack()
        tk.Label(card3, text="Faturamento Total", 
                font=('Segoe UI', 12), 
                bg='white', fg='#7f8c8d').pack(pady=(0, 20))
        
        # Ações rápidas
        acoes_frame = tk.Frame(frame, bg='#f0f0f0')
        acoes_frame.pack(pady=30, padx=20, fill='x')
        
        tk.Label(acoes_frame, text="⚡ Ações Rápidas", 
                font=('Segoe UI', 16, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(anchor='w', pady=(0, 15))
        
        # Botões de ação rápida
        botoes_frame = tk.Frame(acoes_frame, bg='#f0f0f0')
        botoes_frame.pack(fill='x')
        
        btn_nova_nf = tk.Button(botoes_frame, text="📄 Nova Nota Fiscal", 
                               font=('Segoe UI', 12, 'bold'),
                               bg='#3498db', fg='white', relief='flat',
                               command=lambda: self.notebook.select(3), cursor='hand2')
        btn_nova_nf.pack(side='left', padx=(0, 10))
        
        btn_produtos = tk.Button(botoes_frame, text="📦 Gerenciar Produtos", 
                                font=('Segoe UI', 12, 'bold'),
                                bg='#e67e22', fg='white', relief='flat',
                                command=lambda: self.notebook.select(2), cursor='hand2')
        btn_produtos.pack(side='left', padx=(0, 10))
        
        btn_empresa = tk.Button(botoes_frame, text="🏢 Dados da Empresa", 
                               font=('Segoe UI', 12, 'bold'),
                               bg='#9b59b6', fg='white', relief='flat',
                               command=lambda: self.notebook.select(1), cursor='hand2')
        btn_empresa.pack(side='left', padx=(0, 10))
        
        btn_cupom = tk.Button(botoes_frame, text="🎫 Cupom Fiscal", 
                             font=('Segoe UI', 12, 'bold'),
                             bg='#f39c12', fg='white', relief='flat',
                             command=lambda: self.notebook.select(4), cursor='hand2')
        btn_cupom.pack(side='left', padx=(0, 10))
        
        btn_historico = tk.Button(botoes_frame, text="📋 Ver Histórico", 
                                 font=('Segoe UI', 12, 'bold'),
                                 bg='#34495e', fg='white', relief='flat',
                                 command=lambda: self.notebook.select(5), cursor='hand2')
        btn_historico.pack(side='left')
    
    def criar_aba_empresa(self):
        """Cria a aba de dados da empresa"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🏢 Empresa")
        
        # Título
        tk.Label(frame, text="🏢 Dados da Empresa", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(frame, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=50, fill='both', expand=True)
        
        # Card dos dados
        card_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        card_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título do card
        tk.Label(card_frame, text="📋 Informações da Empresa", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack(pady=20)
        
        # Frame para campos
        campos_frame = tk.Frame(card_frame, bg='white')
        campos_frame.pack(pady=20, padx=50, fill='both', expand=True)
        
        # Campos da empresa
        campos = [
            ("🏢 Nome da Empresa:", "nome", "Digite o nome da empresa"),
            ("📄 CNPJ:", "cnpj", "00.000.000/0001-00"),
            ("📍 Endereço:", "endereco", "Rua, Número, Bairro"),
            ("🏙️ Cidade/Estado:", "cidade", "São Paulo - SP"),
            ("📮 CEP:", "cep", "00000-000"),
            ("📞 Telefone:", "telefone", "(00) 0000-0000"),
            ("📧 Email:", "email", "empresa@email.com"),
            ("🏛️ Inscrição Estadual:", "inscricao_estadual", "123.456.789.012")
        ]
        
        self.entries_empresa = {}
        
        for i, (label, key, placeholder) in enumerate(campos):
            # Frame para cada campo
            campo_frame = tk.Frame(campos_frame, bg='white')
            campo_frame.pack(fill='x', pady=10)
            
            # Label
            tk.Label(campo_frame, text=label, 
                    font=('Segoe UI', 12, 'bold'), 
                    bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 5))
            
            # Entry
            entry = tk.Entry(campo_frame, font=('Segoe UI', 12), 
                           relief='solid', bd=1, bg='#f8f9fa')
            entry.pack(fill='x', pady=5)
            
            # Inserir valor atual ou placeholder
            valor_atual = self.dados_empresa.get(key, "")
            if valor_atual:
                entry.insert(0, valor_atual)
            else:
                entry.insert(0, placeholder)
                entry.config(fg='#7f8c8d')
            
            # Funções para gerenciar placeholder
            def on_focus_in(event, entry=entry, placeholder=placeholder):
                if entry.get() == placeholder:
                    entry.delete(0, tk.END)
                    entry.config(fg='#2c3e50')
            
            def on_focus_out(event, entry=entry, placeholder=placeholder):
                if not entry.get():
                    entry.insert(0, placeholder)
                    entry.config(fg='#7f8c8d')
            
            # Vincular eventos
            entry.bind('<FocusIn>', on_focus_in)
            entry.bind('<FocusOut>', on_focus_out)
            
            self.entries_empresa[key] = entry
        
        # Botão salvar
        btn_frame = tk.Frame(card_frame, bg='white')
        btn_frame.pack(pady=30)
        
        btn_salvar = tk.Button(btn_frame, text="💾 Salvar Dados da Empresa", 
                              font=('Segoe UI', 14, 'bold'),
                              bg='#27ae60', fg='white', relief='flat',
                              command=self.salvar_dados_empresa, cursor='hand2')
        btn_salvar.pack()
    
    def fazer_logout(self):
        """Realiza o logout do usuário"""
        resposta = messagebox.askyesno("🚪 Sair", "Tem certeza que deseja sair do sistema?")
        if resposta:
            self.usuario_atual = None
            self.criar_tela_login()
    
    def salvar_dados_empresa(self):
        """Salva os dados da empresa"""
        # Validar CNPJ da empresa
        cnpj_empresa = self.entries_empresa['cnpj'].get().strip()
        if cnpj_empresa and cnpj_empresa != "00.000.000/0001-00" and not self.validar_cnpj(cnpj_empresa):
            messagebox.showerror("❌ Erro", "CNPJ da empresa inválido!")
            return
        
        # Salvar dados
        for key, entry in self.entries_empresa.items():
            valor = entry.get().strip()
            
            # Não salvar placeholders
            placeholders = {
                "nome": "Digite o nome da empresa",
                "cnpj": "00.000.000/0001-00",
                "endereco": "Rua, Número, Bairro",
                "cidade": "São Paulo - SP",
                "cep": "00000-000",
                "telefone": "(00) 0000-0000",
                "email": "empresa@email.com",
                "inscricao_estadual": "123.456.789.012"
            }
            
            if valor == placeholders.get(key, ""):
                valor = ""  # Salvar como vazio se for placeholder
            
            # Formatar CNPJ se for válido
            if key == 'cnpj' and valor and valor != "00.000.000/0001-00" and self.validar_cnpj(valor):
                valor = self.formatar_cnpj(valor)
                entry.delete(0, tk.END)
                entry.insert(0, valor)
            
            self.dados_empresa[key] = valor
        
        self.salvar_dados()
        messagebox.showinfo("✅ Sucesso", "Dados da empresa salvos com sucesso!")
    
    def validar_cnpj(self, cnpj):
        """Valida CNPJ brasileiro"""
        # Remove caracteres não numéricos
        cnpj = ''.join(filter(str.isdigit, cnpj))
        
        # Verifica se tem 14 dígitos
        if len(cnpj) != 14:
            return False
        
        # Verifica se todos os dígitos são iguais
        if cnpj == cnpj[0] * 14:
            return False
        
        # Calcula primeiro dígito verificador
        multiplicadores1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        soma = sum(int(cnpj[i]) * multiplicadores1[i] for i in range(12))
        resto = soma % 11
        digito1 = 0 if resto < 2 else 11 - resto
        
        # Calcula segundo dígito verificador
        multiplicadores2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        soma = sum(int(cnpj[i]) * multiplicadores2[i] for i in range(13))
        resto = soma % 11
        digito2 = 0 if resto < 2 else 11 - resto
        
        # Verifica se os dígitos calculados são iguais aos do CNPJ
        return cnpj[-2:] == f"{digito1}{digito2}"
    
    def formatar_cnpj(self, cnpj):
        """Formata CNPJ no padrão XX.XXX.XXX/XXXX-XX"""
        cnpj = ''.join(filter(str.isdigit, cnpj))
        if len(cnpj) == 14:
            return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"
        return cnpj
    
    def salvar_dados(self):
        """Salva todos os dados do sistema"""
        dados = {
            "dados_empresa": self.dados_empresa,
            "produtos": self.produtos,
            "notas_fiscais": self.notas_fiscais
        }
        
        try:
            with open("dados_sistema.json", "w", encoding="utf-8") as f:
                json.dump(dados, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Erro ao salvar dados: {e}")
    
    def carregar_dados(self):
        """Carrega os dados salvos do sistema"""
        try:
            if os.path.exists("dados_sistema.json"):
                with open("dados_sistema.json", "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    
                    # Carregar dados da empresa
                    dados_empresa = dados.get("dados_empresa", {})
                    if dados_empresa:
                        self.dados_empresa.update(dados_empresa)
                    
                    self.produtos = dados.get("produtos", [])
                    self.notas_fiscais = dados.get("notas_fiscais", [])
        except Exception as e:
            print(f"Erro ao carregar dados: {e}")
    
    def criar_aba_produtos(self):
        """Cria a aba de gerenciamento de produtos"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📦 Produtos")
        
        # Título
        tk.Label(frame, text="📦 Gerenciamento de Produtos", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(frame, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Frame esquerdo - Cadastro
        cadastro_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        cadastro_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(cadastro_frame, text="➕ Cadastrar Produto", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack(pady=20)
        
        # Campos do produto
        campos_produto = [
            ("🍞 Nome do Produto:", "nome"),
            ("💰 Preço Unitário (R$):", "preco"),
            ("📝 Descrição:", "descricao"),
            ("🏷️ Código:", "codigo")
        ]
        
        self.entries_produto = {}
        
        for label, key in campos_produto:
            campo_frame = tk.Frame(cadastro_frame, bg='white')
            campo_frame.pack(fill='x', pady=10, padx=20)
            
            tk.Label(campo_frame, text=label, 
                    font=('Segoe UI', 12, 'bold'), 
                    bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 5))
            
            if key == "descricao":
                entry = tk.Text(campo_frame, height=3, font=('Segoe UI', 12), 
                              relief='solid', bd=1, bg='#f8f9fa')
                entry.pack(fill='x', pady=5)
            else:
                entry = tk.Entry(campo_frame, font=('Segoe UI', 12), 
                               relief='solid', bd=1, bg='#f8f9fa')
                entry.pack(fill='x', pady=5)
            
            self.entries_produto[key] = entry
        
        # Botões
        botoes_frame = tk.Frame(cadastro_frame, bg='white')
        botoes_frame.pack(pady=20)
        
        btn_adicionar = tk.Button(botoes_frame, text="➕ Adicionar Produto", 
                                 font=('Segoe UI', 12, 'bold'),
                                 bg='#27ae60', fg='white', relief='flat',
                                 command=self.adicionar_produto, cursor='hand2')
        btn_adicionar.pack(side='left', padx=(0, 10))
        
        btn_limpar = tk.Button(botoes_frame, text="🧹 Limpar Campos", 
                              font=('Segoe UI', 12, 'bold'),
                              bg='#95a5a6', fg='white', relief='flat',
                              command=self.limpar_campos_produto, cursor='hand2')
        btn_limpar.pack(side='left')
        
        # Frame direito - Lista de produtos
        lista_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        lista_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        tk.Label(lista_frame, text="📋 Lista de Produtos", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack(pady=20)
        
        # Treeview para produtos
        colunas = ('Código', 'Nome', 'Preço', 'Descrição')
        self.tree_produtos = ttk.Treeview(lista_frame, columns=colunas, show='headings', height=15)
        
        for col in colunas:
            self.tree_produtos.heading(col, text=col)
            self.tree_produtos.column(col, width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(lista_frame, orient='vertical', command=self.tree_produtos.yview)
        self.tree_produtos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_produtos.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        scrollbar.pack(side='right', fill='y', pady=20)
        
        # Botões de ação
        acoes_frame = tk.Frame(lista_frame, bg='white')
        acoes_frame.pack(pady=20)
        
        btn_editar = tk.Button(acoes_frame, text="✏️ Editar", 
                              font=('Segoe UI', 10, 'bold'),
                              bg='#f39c12', fg='white', relief='flat',
                              command=self.editar_produto, cursor='hand2')
        btn_editar.pack(side='left', padx=(0, 10))
        
        btn_excluir = tk.Button(acoes_frame, text="🗑️ Excluir", 
                               font=('Segoe UI', 10, 'bold'),
                               bg='#e74c3c', fg='white', relief='flat',
                               command=self.excluir_produto, cursor='hand2')
        btn_excluir.pack(side='left')
        
        # Carregar produtos existentes
        self.carregar_produtos_treeview()
    
    def criar_aba_nota_fiscal(self):
        """Cria a aba de geração de nota fiscal"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📄 Nota Fiscal")
        
        # Título
        tk.Label(frame, text="📄 Gerar Nota Fiscal Eletrônica (NFC-e)", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(frame, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Frame esquerdo - Dados do cliente
        cliente_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        cliente_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(cliente_frame, text="👤 Dados do Cliente", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack(pady=20)
        
        # Campos do cliente
        campos_cliente = [
            ("👤 Nome/Razão Social:", "nome_cliente"),
            ("📄 CPF/CNPJ:", "cpf_cnpj_cliente"),
            ("📍 Endereço:", "endereco_cliente"),
            ("📧 Email:", "email_cliente")
        ]
        
        self.entries_cliente = {}
        
        for label, key in campos_cliente:
            campo_frame = tk.Frame(cliente_frame, bg='white')
            campo_frame.pack(fill='x', pady=10, padx=20)
            
            tk.Label(campo_frame, text=label, 
                    font=('Segoe UI', 12, 'bold'), 
                    bg='white', fg='#2c3e50').pack(anchor='w', pady=(0, 5))
            
            entry = tk.Entry(campo_frame, font=('Segoe UI', 12), 
                           relief='solid', bd=1, bg='#f8f9fa')
            entry.pack(fill='x', pady=5)
            
            self.entries_cliente[key] = entry
        
        # Frame direito - Itens da nota
        itens_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        itens_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        tk.Label(itens_frame, text="🛒 Itens da Nota Fiscal", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack(pady=20)
        
        # Frame para adicionar itens
        add_item_frame = tk.Frame(itens_frame, bg='white')
        add_item_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(add_item_frame, text="📦 Produto:", 
                font=('Segoe UI', 12, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left', padx=(0, 10))
        
        self.combo_produtos = ttk.Combobox(add_item_frame, font=('Segoe UI', 12), 
                                         state='readonly', width=20)
        self.combo_produtos.pack(side='left', padx=(0, 10))
        
        tk.Label(add_item_frame, text="🔢 Qtd:", 
                font=('Segoe UI', 12, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left', padx=(0, 10))
        
        self.entry_quantidade = tk.Entry(add_item_frame, font=('Segoe UI', 12), 
                                       relief='solid', bd=1, bg='#f8f9fa', width=8)
        self.entry_quantidade.pack(side='left', padx=(0, 10))
        self.entry_quantidade.insert(0, "1")
        
        btn_adicionar_item = tk.Button(add_item_frame, text="➕ Adicionar", 
                                      font=('Segoe UI', 10, 'bold'),
                                      bg='#27ae60', fg='white', relief='flat',
                                      command=self.adicionar_item_nf, cursor='hand2')
        btn_adicionar_item.pack(side='left')
        
        # Treeview para itens
        colunas_itens = ('Produto', 'Qtd', 'Preço Unit.', 'Total')
        self.tree_itens_nf = ttk.Treeview(itens_frame, columns=colunas_itens, show='headings', height=10)
        
        for col in colunas_itens:
            self.tree_itens_nf.heading(col, text=col)
            self.tree_itens_nf.column(col, width=120)
        
        self.tree_itens_nf.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Total da nota
        total_frame = tk.Frame(itens_frame, bg='white')
        total_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(total_frame, text="💰 Total da Nota:", 
                font=('Segoe UI', 14, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.label_total_nf = tk.Label(total_frame, text="R$ 0,00", 
                                      font=('Segoe UI', 16, 'bold'), 
                                      bg='white', fg='#27ae60')
        self.label_total_nf.pack(side='right')
        
        # Botões de ação
        acoes_nf_frame = tk.Frame(frame, bg='#f0f0f0')
        acoes_nf_frame.pack(pady=20)
        
        btn_gerar_nf = tk.Button(acoes_nf_frame, text="📄 Gerar NFC-e", 
                                font=('Segoe UI', 14, 'bold'),
                                bg='#3498db', fg='white', relief='flat',
                                command=self.gerar_nfce, cursor='hand2')
        btn_gerar_nf.pack(side='left', padx=(0, 10))
        
        btn_limpar_nf = tk.Button(acoes_nf_frame, text="🧹 Limpar", 
                                 font=('Segoe UI', 14, 'bold'),
                                 bg='#95a5a6', fg='white', relief='flat',
                                 command=self.limpar_nota_fiscal, cursor='hand2')
        btn_limpar_nf.pack(side='left')
        
        # Inicializar dados
        self.itens_nota_fiscal = []
        self.carregar_produtos_combo()
    
    def criar_aba_cupom_fiscal(self):
        """Cria a aba de cupom fiscal"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🎫 Cupom Fiscal")
        
        # Título
        tk.Label(frame, text="🎫 Cupom Fiscal Eletrônico (CF-e)", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(frame, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Frame esquerdo - Itens do cupom
        itens_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        itens_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(itens_frame, text="🛒 Itens do Cupom", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack(pady=20)
        
        # Frame para adicionar itens
        add_item_frame = tk.Frame(itens_frame, bg='white')
        add_item_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(add_item_frame, text="📦 Produto:", 
                font=('Segoe UI', 12, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left', padx=(0, 10))
        
        self.combo_produtos_cupom = ttk.Combobox(add_item_frame, font=('Segoe UI', 12), 
                                               state='readonly', width=20)
        self.combo_produtos_cupom.pack(side='left', padx=(0, 10))
        
        tk.Label(add_item_frame, text="🔢 Qtd:", 
                font=('Segoe UI', 12, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left', padx=(0, 10))
        
        self.entry_quantidade_cupom = tk.Entry(add_item_frame, font=('Segoe UI', 12), 
                                             relief='solid', bd=1, bg='#f8f9fa', width=8)
        self.entry_quantidade_cupom.pack(side='left', padx=(0, 10))
        self.entry_quantidade_cupom.insert(0, "1")
        
        btn_adicionar_item_cupom = tk.Button(add_item_frame, text="➕ Adicionar", 
                                           font=('Segoe UI', 10, 'bold'),
                                           bg='#27ae60', fg='white', relief='flat',
                                           command=self.adicionar_item_cupom, cursor='hand2')
        btn_adicionar_item_cupom.pack(side='left')
        
        # Treeview para itens do cupom
        colunas_itens = ('Produto', 'Qtd', 'Preço Unit.', 'Total')
        self.tree_itens_cupom = ttk.Treeview(itens_frame, columns=colunas_itens, show='headings', height=15)
        
        for col in colunas_itens:
            self.tree_itens_cupom.heading(col, text=col)
            self.tree_itens_cupom.column(col, width=120)
        
        self.tree_itens_cupom.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Total do cupom
        total_frame = tk.Frame(itens_frame, bg='white')
        total_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(total_frame, text="💰 Total do Cupom:", 
                font=('Segoe UI', 14, 'bold'), 
                bg='white', fg='#2c3e50').pack(side='left')
        
        self.label_total_cupom = tk.Label(total_frame, text="R$ 0,00", 
                                        font=('Segoe UI', 16, 'bold'), 
                                        bg='white', fg='#27ae60')
        self.label_total_cupom.pack(side='right')
        
        # Botões de ação
        acoes_cupom_frame = tk.Frame(frame, bg='#f0f0f0')
        acoes_cupom_frame.pack(pady=20)
        
        btn_gerar_cupom = tk.Button(acoes_cupom_frame, text="🎫 Gerar Cupom Fiscal", 
                                   font=('Segoe UI', 14, 'bold'),
                                   bg='#f39c12', fg='white', relief='flat',
                                   command=self.gerar_cupom_fiscal, cursor='hand2')
        btn_gerar_cupom.pack(side='left', padx=(0, 10))
        
        btn_limpar_cupom = tk.Button(acoes_cupom_frame, text="🧹 Limpar", 
                                    font=('Segoe UI', 14, 'bold'),
                                    bg='#95a5a6', fg='white', relief='flat',
                                    command=self.limpar_cupom_fiscal, cursor='hand2')
        btn_limpar_cupom.pack(side='left')
        
        # Inicializar dados
        self.itens_cupom_fiscal = []
        self.carregar_produtos_combo_cupom()
    
    def criar_aba_historico(self):
        """Cria a aba de histórico"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📋 Histórico")
        
        # Título
        tk.Label(frame, text="📋 Histórico de Documentos Fiscais", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(frame, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Treeview para histórico
        colunas_historico = ('Data/Hora', 'Tipo', 'Número', 'Cliente', 'Total', 'Status')
        self.tree_historico = ttk.Treeview(main_frame, columns=colunas_historico, show='headings', height=20)
        
        for col in colunas_historico:
            self.tree_historico.heading(col, text=col)
            self.tree_historico.column(col, width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(main_frame, orient='vertical', command=self.tree_historico.yview)
        self.tree_historico.configure(yscrollcommand=scrollbar.set)
        
        self.tree_historico.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botões de ação
        acoes_hist_frame = tk.Frame(frame, bg='#f0f0f0')
        acoes_hist_frame.pack(pady=20)
        
        btn_visualizar = tk.Button(acoes_hist_frame, text="👁️ Visualizar", 
                                 font=('Segoe UI', 12, 'bold'),
                                 bg='#3498db', fg='white', relief='flat',
                                 command=self.visualizar_documento, cursor='hand2')
        btn_visualizar.pack(side='left', padx=(0, 10))
        
        btn_imprimir = tk.Button(acoes_hist_frame, text="🖨️ Imprimir", 
                               font=('Segoe UI', 12, 'bold'),
                               bg='#e67e22', fg='white', relief='flat',
                               command=self.imprimir_documento, cursor='hand2')
        btn_imprimir.pack(side='left', padx=(0, 10))
        
        btn_excluir_doc = tk.Button(acoes_hist_frame, text="🗑️ Excluir", 
                                  font=('Segoe UI', 12, 'bold'),
                                  bg='#e74c3c', fg='white', relief='flat',
                                  command=self.excluir_documento, cursor='hand2')
        btn_excluir_doc.pack(side='left')
        
        # Carregar histórico
        self.carregar_historico()
    
    def criar_aba_relatorios(self):
        """Cria a aba de relatórios"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📊 Relatórios")
        
        # Título
        tk.Label(frame, text="📊 Relatórios e Estatísticas", 
                font=('Segoe UI', 20, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(frame, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Cards de relatórios
        relatorios_frame = tk.Frame(main_frame, bg='#f0f0f0')
        relatorios_frame.pack(fill='x')
        
        # Card 1 - Relatório de Vendas
        card1 = tk.Frame(relatorios_frame, bg='white', relief='raised', bd=2)
        card1.pack(side='left', padx=10, fill='both', expand=True)
        
        tk.Label(card1, text="📈", font=('Segoe UI', 40), 
                bg='white', fg='#3498db').pack(pady=(20, 10))
        tk.Label(card1, text="Relatório de Vendas", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack()
        tk.Label(card1, text="Análise detalhada das vendas", 
                font=('Segoe UI', 12), 
                bg='white', fg='#7f8c8d').pack(pady=(0, 20))
        
        btn_rel_vendas = tk.Button(card1, text="📊 Gerar Relatório", 
                                 font=('Segoe UI', 12, 'bold'),
                                 bg='#3498db', fg='white', relief='flat',
                                 command=self.gerar_relatorio_vendas, cursor='hand2')
        btn_rel_vendas.pack(pady=(0, 20))
        
        # Card 2 - Relatório de Produtos
        card2 = tk.Frame(relatorios_frame, bg='white', relief='raised', bd=2)
        card2.pack(side='left', padx=10, fill='both', expand=True)
        
        tk.Label(card2, text="📦", font=('Segoe UI', 40), 
                bg='white', fg='#e67e22').pack(pady=(20, 10))
        tk.Label(card2, text="Relatório de Produtos", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack()
        tk.Label(card2, text="Estoque e produtos mais vendidos", 
                font=('Segoe UI', 12), 
                bg='white', fg='#7f8c8d').pack(pady=(0, 20))
        
        btn_rel_produtos = tk.Button(card2, text="📊 Gerar Relatório", 
                                   font=('Segoe UI', 12, 'bold'),
                                   bg='#e67e22', fg='white', relief='flat',
                                   command=self.gerar_relatorio_produtos, cursor='hand2')
        btn_rel_produtos.pack(pady=(0, 20))
        
        # Card 3 - Relatório Fiscal
        card3 = tk.Frame(relatorios_frame, bg='white', relief='raised', bd=2)
        card3.pack(side='left', padx=10, fill='both', expand=True)
        
        tk.Label(card3, text="🏛️", font=('Segoe UI', 40), 
                bg='white', fg='#9b59b6').pack(pady=(20, 10))
        tk.Label(card3, text="Relatório Fiscal", 
                font=('Segoe UI', 16, 'bold'), 
                bg='white', fg='#2c3e50').pack()
        tk.Label(card3, text="Documentos fiscais emitidos", 
                font=('Segoe UI', 12), 
                bg='white', fg='#7f8c8d').pack(pady=(0, 20))
        
        btn_rel_fiscal = tk.Button(card3, text="📊 Gerar Relatório", 
                                 font=('Segoe UI', 12, 'bold'),
                                 bg='#9b59b6', fg='white', relief='flat',
                                 command=self.gerar_relatorio_fiscal, cursor='hand2')
        btn_rel_fiscal.pack(pady=(0, 20))
    
    # ===== FUNÇÕES DE PRODUTOS =====
    def adicionar_produto(self):
        """Adiciona um novo produto"""
        try:
            nome = self.entries_produto['nome'].get().strip()
            preco = self.entries_produto['preco'].get().strip()
            descricao = self.entries_produto['descricao'].get('1.0', tk.END).strip()
            codigo = self.entries_produto['codigo'].get().strip()
            
            if not nome or not preco or not codigo:
                messagebox.showerror("❌ Erro", "Preencha todos os campos obrigatórios!")
                return
            
            try:
                preco = float(preco.replace(',', '.'))
            except ValueError:
                messagebox.showerror("❌ Erro", "Preço inválido!")
                return
            
            produto = {
                'id': len(self.produtos) + 1,
                'nome': nome,
                'preco': preco,
                'descricao': descricao,
                'codigo': codigo
            }
            
            self.produtos.append(produto)
            self.salvar_dados()
            self.carregar_produtos_treeview()
            self.limpar_campos_produto()
            messagebox.showinfo("✅ Sucesso", "Produto adicionado com sucesso!")
            
        except Exception as e:
            messagebox.showerror("❌ Erro", f"Erro ao adicionar produto: {e}")
    
    def limpar_campos_produto(self):
        """Limpa os campos de produto"""
        for key, entry in self.entries_produto.items():
            if key == 'descricao':
                entry.delete('1.0', tk.END)
            else:
                entry.delete(0, tk.END)
    
    def carregar_produtos_treeview(self):
        """Carrega produtos na treeview"""
        for item in self.tree_produtos.get_children():
            self.tree_produtos.delete(item)
        
        for produto in self.produtos:
            # Compatibilidade com estrutura antiga
            nome = produto.get('nome', produto.get('descricao', 'Produto'))
            descricao = produto.get('descricao', produto.get('nome', ''))
            
            self.tree_produtos.insert('', 'end', values=(
                produto['codigo'],
                nome,
                f"R$ {produto['preco']:.2f}".replace('.', ','),
                descricao[:50] + "..." if len(descricao) > 50 else descricao
            ))
    
    def editar_produto(self):
        """Edita produto selecionado"""
        selection = self.tree_produtos.selection()
        if not selection:
            messagebox.showwarning("⚠️ Aviso", "Selecione um produto para editar!")
            return
        
        # Implementar edição
        messagebox.showinfo("ℹ️ Info", "Funcionalidade de edição será implementada!")
    
    def excluir_produto(self):
        """Exclui produto selecionado"""
        selection = self.tree_produtos.selection()
        if not selection:
            messagebox.showwarning("⚠️ Aviso", "Selecione um produto para excluir!")
            return
        
        resposta = messagebox.askyesno("🗑️ Confirmar", "Tem certeza que deseja excluir este produto?")
        if resposta:
            # Implementar exclusão
            messagebox.showinfo("ℹ️ Info", "Funcionalidade de exclusão será implementada!")
    
    # ===== FUNÇÕES DE NOTA FISCAL =====
    def carregar_produtos_combo(self):
        """Carrega produtos no combobox"""
        produtos_nomes = []
        for p in self.produtos:
            nome = p.get('nome', p.get('descricao', 'Produto'))
            produtos_nomes.append(f"{p['codigo']} - {nome}")
        
        self.combo_produtos['values'] = produtos_nomes
        if produtos_nomes:
            self.combo_produtos.set(produtos_nomes[0])
    
    def adicionar_item_nf(self):
        """Adiciona item à nota fiscal"""
        try:
            produto_selecionado = self.combo_produtos.get()
            quantidade = self.entry_quantidade.get().strip()
            
            if not produto_selecionado or not quantidade:
                messagebox.showerror("❌ Erro", "Selecione um produto e informe a quantidade!")
                return
            
            try:
                quantidade = int(quantidade)
                if quantidade <= 0:
                    raise ValueError()
            except ValueError:
                messagebox.showerror("❌ Erro", "Quantidade inválida!")
                return
            
            # Encontrar produto
            codigo_produto = produto_selecionado.split(' - ')[0]
            produto = next((p for p in self.produtos if p['codigo'] == codigo_produto), None)
            
            if not produto:
                messagebox.showerror("❌ Erro", "Produto não encontrado!")
                return
            
            item = {
                'produto': produto,
                'quantidade': quantidade,
                'preco_unitario': produto['preco'],
                'total': produto['preco'] * quantidade
            }
            
            self.itens_nota_fiscal.append(item)
            self.atualizar_tree_itens_nf()
            self.calcular_total_nf()
            
            # Limpar campos
            self.entry_quantidade.delete(0, tk.END)
            self.entry_quantidade.insert(0, "1")
            
        except Exception as e:
            messagebox.showerror("❌ Erro", f"Erro ao adicionar item: {e}")
    
    def atualizar_tree_itens_nf(self):
        """Atualiza a treeview de itens da NF"""
        for item in self.tree_itens_nf.get_children():
            self.tree_itens_nf.delete(item)
        
        for item in self.itens_nota_fiscal:
            nome_produto = item['produto'].get('nome', item['produto'].get('descricao', 'Produto'))
            self.tree_itens_nf.insert('', 'end', values=(
                nome_produto,
                item['quantidade'],
                f"R$ {item['preco_unitario']:.2f}".replace('.', ','),
                f"R$ {item['total']:.2f}".replace('.', ',')
            ))
    
    def calcular_total_nf(self):
        """Calcula o total da nota fiscal"""
        total = sum(item['total'] for item in self.itens_nota_fiscal)
        self.label_total_nf.config(text=f"R$ {total:.2f}".replace('.', ','))
    
    def gerar_nfce(self):
        """Gera NFC-e conforme legislação brasileira"""
        if not self.itens_nota_fiscal:
            messagebox.showerror("❌ Erro", "Adicione itens à nota fiscal!")
            return
        
        if not self.dados_empresa.get('nome'):
            messagebox.showerror("❌ Erro", "Configure os dados da empresa primeiro!")
            return
        
        try:
            # Gerar número da NF
            numero_nf = len(self.notas_fiscais) + 1
            
            # Dados do cliente
            cliente = {
                'nome': self.entries_cliente['nome_cliente'].get().strip() or "Consumidor Final",
                'cpf_cnpj': self.entries_cliente['cpf_cnpj_cliente'].get().strip() or "",
                'endereco': self.entries_cliente['endereco_cliente'].get().strip() or "",
                'email': self.entries_cliente['email_cliente'].get().strip() or ""
            }
            
            # Calcular totais
            subtotal = sum(item['total'] for item in self.itens_nota_fiscal)
            icms = subtotal * 0.18  # 18% ICMS
            total = subtotal + icms
            
            # Criar NFC-e
            nfce = {
                'numero': numero_nf,
                'data_hora': datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                'tipo': 'NFC-e',
                'modelo': '65',  # Modelo 65 para NFC-e
                'cliente': cliente,
                'itens': self.itens_nota_fiscal.copy(),
                'subtotal': subtotal,
                'icms': icms,
                'total': total,
                'status': 'Autorizada',
                'chave_acesso': self.gerar_chave_acesso(),
                'protocolo': self.gerar_protocolo()
            }
            
            # Adicionar à lista
            self.notas_fiscais.append(nfce)
            self.salvar_dados()
            
            # Gerar DANFE
            self.gerar_danfe(nfce)
            
            # Gerar XML
            self.gerar_xml_nfce(nfce)
            
            messagebox.showinfo("✅ Sucesso", f"NFC-e {numero_nf} gerada com sucesso!\n\nDANFE e XML salvos na pasta do sistema.")
            
            # Limpar nota fiscal
            self.limpar_nota_fiscal()
            
        except Exception as e:
            messagebox.showerror("❌ Erro", f"Erro ao gerar NFC-e: {e}")
    
    def limpar_nota_fiscal(self):
        """Limpa a nota fiscal"""
        self.itens_nota_fiscal = []
        self.atualizar_tree_itens_nf()
        self.calcular_total_nf()
        
        for entry in self.entries_cliente.values():
            entry.delete(0, tk.END)
    
    # ===== FUNÇÕES DE CUPOM FISCAL =====
    def carregar_produtos_combo_cupom(self):
        """Carrega produtos no combobox do cupom"""
        produtos_nomes = []
        for p in self.produtos:
            nome = p.get('nome', p.get('descricao', 'Produto'))
            produtos_nomes.append(f"{p['codigo']} - {nome}")
        
        self.combo_produtos_cupom['values'] = produtos_nomes
        if produtos_nomes:
            self.combo_produtos_cupom.set(produtos_nomes[0])
    
    def adicionar_item_cupom(self):
        """Adiciona item ao cupom fiscal"""
        try:
            produto_selecionado = self.combo_produtos_cupom.get()
            quantidade = self.entry_quantidade_cupom.get().strip()
            
            if not produto_selecionado or not quantidade:
                messagebox.showerror("❌ Erro", "Selecione um produto e informe a quantidade!")
                return
            
            try:
                quantidade = int(quantidade)
                if quantidade <= 0:
                    raise ValueError()
            except ValueError:
                messagebox.showerror("❌ Erro", "Quantidade inválida!")
                return
            
            # Encontrar produto
            codigo_produto = produto_selecionado.split(' - ')[0]
            produto = next((p for p in self.produtos if p['codigo'] == codigo_produto), None)
            
            if not produto:
                messagebox.showerror("❌ Erro", "Produto não encontrado!")
                return
            
            item = {
                'produto': produto,
                'quantidade': quantidade,
                'preco_unitario': produto['preco'],
                'total': produto['preco'] * quantidade
            }
            
            self.itens_cupom_fiscal.append(item)
            self.atualizar_tree_itens_cupom()
            self.calcular_total_cupom()
            
            # Limpar campos
            self.entry_quantidade_cupom.delete(0, tk.END)
            self.entry_quantidade_cupom.insert(0, "1")
            
        except Exception as e:
            messagebox.showerror("❌ Erro", f"Erro ao adicionar item: {e}")
    
    def atualizar_tree_itens_cupom(self):
        """Atualiza a treeview de itens do cupom"""
        for item in self.tree_itens_cupom.get_children():
            self.tree_itens_cupom.delete(item)
        
        for item in self.itens_cupom_fiscal:
            nome_produto = item['produto'].get('nome', item['produto'].get('descricao', 'Produto'))
            self.tree_itens_cupom.insert('', 'end', values=(
                nome_produto,
                item['quantidade'],
                f"R$ {item['preco_unitario']:.2f}".replace('.', ','),
                f"R$ {item['total']:.2f}".replace('.', ',')
            ))
    
    def calcular_total_cupom(self):
        """Calcula o total do cupom fiscal"""
        total = sum(item['total'] for item in self.itens_cupom_fiscal)
        self.label_total_cupom.config(text=f"R$ {total:.2f}".replace('.', ','))
    
    def gerar_cupom_fiscal(self):
        """Gera cupom fiscal eletrônico (CF-e)"""
        if not self.itens_cupom_fiscal:
            messagebox.showerror("❌ Erro", "Adicione itens ao cupom fiscal!")
            return
        
        if not self.dados_empresa.get('nome'):
            messagebox.showerror("❌ Erro", "Configure os dados da empresa primeiro!")
            return
        
        try:
            # Gerar número do cupom
            numero_cupom = len([nf for nf in self.notas_fiscais if nf['tipo'] == 'CF-e']) + 1
            
            # Calcular totais
            subtotal = sum(item['total'] for item in self.itens_cupom_fiscal)
            icms = subtotal * 0.18  # 18% ICMS
            total = subtotal + icms
            
            # Criar CF-e
            cfe = {
                'numero': numero_cupom,
                'data_hora': datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                'tipo': 'CF-e',
                'modelo': '66',  # Modelo 66 para CF-e
                'cliente': {'nome': 'Consumidor Final'},
                'itens': self.itens_cupom_fiscal.copy(),
                'subtotal': subtotal,
                'icms': icms,
                'total': total,
                'status': 'Autorizado',
                'chave_acesso': self.gerar_chave_acesso(),
                'protocolo': self.gerar_protocolo()
            }
            
            # Adicionar à lista
            self.notas_fiscais.append(cfe)
            self.salvar_dados()
            
            # Gerar DANFE
            self.gerar_danfe(cfe)
            
            # Gerar XML
            self.gerar_xml_cfe(cfe)
            
            messagebox.showinfo("✅ Sucesso", f"CF-e {numero_cupom} gerado com sucesso!\n\nDANFE e XML salvos na pasta do sistema.")
            
            # Limpar cupom fiscal
            self.limpar_cupom_fiscal()
            
        except Exception as e:
            messagebox.showerror("❌ Erro", f"Erro ao gerar CF-e: {e}")
    
    def limpar_cupom_fiscal(self):
        """Limpa o cupom fiscal"""
        self.itens_cupom_fiscal = []
        self.atualizar_tree_itens_cupom()
        self.calcular_total_cupom()
    
    # ===== FUNÇÕES DE HISTÓRICO =====
    def carregar_historico(self):
        """Carrega histórico de documentos"""
        for item in self.tree_historico.get_children():
            self.tree_historico.delete(item)
        
        for doc in self.notas_fiscais:
            self.tree_historico.insert('', 'end', values=(
                doc['data_hora'],
                doc['tipo'],
                doc['numero'],
                doc['cliente'].get('nome', 'N/A'),
                f"R$ {doc['total']:.2f}".replace('.', ','),
                doc['status']
            ))
    
    def visualizar_documento(self):
        """Visualiza documento selecionado"""
        selection = self.tree_historico.selection()
        if not selection:
            messagebox.showwarning("⚠️ Aviso", "Selecione um documento para visualizar!")
            return
        
        messagebox.showinfo("ℹ️ Info", "Funcionalidade de visualização será implementada!")
    
    def imprimir_documento(self):
        """Imprime documento selecionado"""
        selection = self.tree_historico.selection()
        if not selection:
            messagebox.showwarning("⚠️ Aviso", "Selecione um documento para imprimir!")
            return
        
        messagebox.showinfo("ℹ️ Info", "Funcionalidade de impressão será implementada!")
    
    def excluir_documento(self):
        """Exclui documento selecionado"""
        selection = self.tree_historico.selection()
        if not selection:
            messagebox.showwarning("⚠️ Aviso", "Selecione um documento para excluir!")
            return
        
        resposta = messagebox.askyesno("🗑️ Confirmar", "Tem certeza que deseja excluir este documento?")
        if resposta:
            messagebox.showinfo("ℹ️ Info", "Funcionalidade de exclusão será implementada!")
    
    # ===== FUNÇÕES DE RELATÓRIOS =====
    def gerar_relatorio_vendas(self):
        """Gera relatório de vendas"""
        messagebox.showinfo("ℹ️ Info", "Relatório de vendas será implementado!")
    
    def gerar_relatorio_produtos(self):
        """Gera relatório de produtos"""
        messagebox.showinfo("ℹ️ Info", "Relatório de produtos será implementado!")
    
    def gerar_relatorio_fiscal(self):
        """Gera relatório fiscal"""
        messagebox.showinfo("ℹ️ Info", "Relatório fiscal será implementado!")
    
    # ===== FUNÇÕES AUXILIARES =====
    def gerar_chave_acesso(self):
        """Gera chave de acesso para documento fiscal"""
        # Simulação de chave de acesso (formato real seria mais complexo)
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_part = str(uuid.uuid4()).replace('-', '')[:20]
        return f"3521{timestamp}{random_part}"
    
    def gerar_protocolo(self):
        """Gera número de protocolo"""
        # Simulação de protocolo
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_part = str(uuid.uuid4()).replace('-', '')[:10]
        return f"{timestamp}{random_part}"
    
    def gerar_danfe(self, documento):
        """Gera DANFE (Documento Auxiliar da Nota Fiscal Eletrônica)"""
        try:
            # Criar diretório se não existir
            os.makedirs('pdfs', exist_ok=True)
            
            # Nome do arquivo
            nome_arquivo = f"pdfs/{documento['tipo']}_{documento['numero']:04d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            
            # Criar PDF
            doc = SimpleDocTemplate(nome_arquivo, pagesize=A4)
            story = []
            
            # Estilos
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=16,
                spaceAfter=30,
                alignment=1  # Centralizado
            )
            
            # Título
            story.append(Paragraph(f"{documento['tipo']} - Nº {documento['numero']:04d}", title_style))
            story.append(Spacer(1, 20))
            
            # Dados da empresa
            story.append(Paragraph(f"<b>EMITENTE:</b> {self.dados_empresa.get('nome', 'N/A')}", styles['Normal']))
            story.append(Paragraph(f"CNPJ: {self.dados_empresa.get('cnpj', 'N/A')}", styles['Normal']))
            story.append(Paragraph(f"Endereço: {self.dados_empresa.get('endereco', 'N/A')}", styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Dados do cliente
            story.append(Paragraph(f"<b>DESTINATÁRIO:</b> {documento['cliente'].get('nome', 'N/A')}", styles['Normal']))
            if documento['cliente'].get('cpf_cnpj'):
                story.append(Paragraph(f"CPF/CNPJ: {documento['cliente']['cpf_cnpj']}", styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Itens
            story.append(Paragraph("<b>ITENS:</b>", styles['Normal']))
            story.append(Spacer(1, 10))
            
            # Tabela de itens
            data = [['Produto', 'Qtd', 'Preço Unit.', 'Total']]
            for item in documento['itens']:
                nome_produto = item['produto'].get('nome', item['produto'].get('descricao', 'Produto'))
                data.append([
                    nome_produto,
                    str(item['quantidade']),
                    f"R$ {item['preco_unitario']:.2f}".replace('.', ','),
                    f"R$ {item['total']:.2f}".replace('.', ',')
                ])
            
            table = Table(data)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(table)
            story.append(Spacer(1, 20))
            
            # Totais
            story.append(Paragraph(f"<b>Subtotal:</b> R$ {documento['subtotal']:.2f}".replace('.', ','), styles['Normal']))
            story.append(Paragraph(f"<b>ICMS:</b> R$ {documento['icms']:.2f}".replace('.', ','), styles['Normal']))
            story.append(Paragraph(f"<b>Total:</b> R$ {documento['total']:.2f}".replace('.', ','), styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Informações fiscais
            story.append(Paragraph(f"<b>Chave de Acesso:</b> {documento['chave_acesso']}", styles['Normal']))
            story.append(Paragraph(f"<b>Protocolo:</b> {documento['protocolo']}", styles['Normal']))
            story.append(Paragraph(f"<b>Data/Hora:</b> {documento['data_hora']}", styles['Normal']))
            
            # Gerar PDF
            doc.build(story)
            
        except Exception as e:
            print(f"Erro ao gerar DANFE: {e}")
    
    def gerar_xml_nfce(self, nfce):
        """Gera XML da NFC-e conforme legislação"""
        try:
            # Criar diretório se não existir
            os.makedirs('xmls', exist_ok=True)
            
            # Nome do arquivo
            nome_arquivo = f"xmls/NFCe_{nfce['numero']:04d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xml"
            
            # Criar XML
            root = ET.Element("nfeProc", xmlns="http://www.portalfiscal.inf.br/nfe")
            
            # Versão
            root.set("versao", "4.00")
            
            # NFe
            nfe = ET.SubElement(root, "NFe")
            
            # InfNFe
            inf_nfe = ET.SubElement(nfe, "infNFe")
            inf_nfe.set("Id", f"NFe{nfce['chave_acesso']}")
            inf_nfe.set("versao", "4.00")
            
            # Ide
            ide = ET.SubElement(inf_nfe, "ide")
            ET.SubElement(ide, "cUF").text = "35"  # SP
            ET.SubElement(ide, "cNF").text = str(nfce['numero'])
            ET.SubElement(ide, "natOp").text = "Venda de mercadoria"
            ET.SubElement(ide, "mod").text = "65"  # NFC-e
            ET.SubElement(ide, "serie").text = "1"
            ET.SubElement(ide, "nNF").text = str(nfce['numero'])
            ET.SubElement(ide, "dhEmi").text = datetime.now().strftime("%Y-%m-%dT%H:%M:%S-03:00")
            ET.SubElement(ide, "tpNF").text = "1"  # Saída
            ET.SubElement(ide, "idDest").text = "1"  # Interna
            ET.SubElement(ide, "cMunFG").text = "3550308"  # São Paulo
            ET.SubElement(ide, "tpImp").text = "4"  # NFC-e
            ET.SubElement(ide, "tpEmis").text = "1"  # Normal
            ET.SubElement(ide, "cDV").text = "1"
            ET.SubElement(ide, "tpAmb").text = "2"  # Homologação
            ET.SubElement(ide, "finNFe").text = "1"  # Normal
            ET.SubElement(ide, "indFinal").text = "1"  # Final
            ET.SubElement(ide, "indPres").text = "1"  # Presencial
            
            # Emit
            emit = ET.SubElement(inf_nfe, "emit")
            ET.SubElement(emit, "CNPJ").text = self.dados_empresa.get('cnpj', '').replace('.', '').replace('/', '').replace('-', '')
            ET.SubElement(emit, "xNome").text = self.dados_empresa.get('nome', '')
            ET.SubElement(emit, "xFant").text = self.dados_empresa.get('nome', '')
            
            # Endereço do emitente
            ender_emit = ET.SubElement(emit, "enderEmit")
            ET.SubElement(ender_emit, "xLgr").text = self.dados_empresa.get('endereco', '')
            ET.SubElement(ender_emit, "nro").text = "1"
            ET.SubElement(ender_emit, "xBairro").text = "Centro"
            ET.SubElement(ender_emit, "xMun").text = "São Paulo"
            ET.SubElement(ender_emit, "xUF").text = "SP"
            ET.SubElement(ender_emit, "CEP").text = self.dados_empresa.get('cep', '').replace('-', '')
            ET.SubElement(ender_emit, "cPais").text = "1058"
            ET.SubElement(ender_emit, "xPais").text = "BRASIL"
            
            # Destinatário
            dest = ET.SubElement(inf_nfe, "dest")
            ET.SubElement(dest, "xNome").text = nfce['cliente'].get('nome', 'Consumidor Final')
            
            # Itens
            det = ET.SubElement(inf_nfe, "det")
            det.set("nItem", "1")
            
            prod = ET.SubElement(det, "prod")
            ET.SubElement(prod, "cProd").text = "001"
            ET.SubElement(prod, "xProd").text = "Produto"
            ET.SubElement(prod, "NCM").text = "00000000"
            ET.SubElement(prod, "CFOP").text = "5102"
            ET.SubElement(prod, "uCom").text = "UN"
            ET.SubElement(prod, "qCom").text = "1"
            ET.SubElement(prod, "vUnCom").text = str(nfce['total'])
            ET.SubElement(prod, "vProd").text = str(nfce['total'])
            
            # Total
            total = ET.SubElement(inf_nfe, "total")
            icms_tot = ET.SubElement(total, "ICMSTot")
            ET.SubElement(icms_tot, "vBC").text = str(nfce['subtotal'])
            ET.SubElement(icms_tot, "vICMS").text = str(nfce['icms'])
            ET.SubElement(icms_tot, "vProd").text = str(nfce['subtotal'])
            ET.SubElement(icms_tot, "vNF").text = str(nfce['total'])
            
            # Transporte
            transp = ET.SubElement(inf_nfe, "transp")
            ET.SubElement(transp, "modFrete").text = "9"  # Sem frete
            
            # Pagamento
            pag = ET.SubElement(inf_nfe, "pag")
            det_pag = ET.SubElement(pag, "detPag")
            ET.SubElement(det_pag, "indPag").text = "0"  # À vista
            ET.SubElement(det_pag, "tPag").text = "01"  # Dinheiro
            ET.SubElement(det_pag, "vPag").text = str(nfce['total'])
            
            # Informações adicionais
            inf_adic = ET.SubElement(inf_nfe, "infAdic")
            ET.SubElement(inf_adic, "infAdFisco").text = "NFC-e gerada pelo sistema"
            
            # Salvar XML
            xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                f.write(xml_str)
                
        except Exception as e:
            print(f"Erro ao gerar XML NFC-e: {e}")
    
    def gerar_xml_cfe(self, cfe):
        """Gera XML do CF-e conforme legislação"""
        try:
            # Criar diretório se não existir
            os.makedirs('xmls', exist_ok=True)
            
            # Nome do arquivo
            nome_arquivo = f"xmls/CFe_{cfe['numero']:04d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xml"
            
            # Criar XML
            root = ET.Element("CFe", xmlns="http://www.portalfiscal.inf.br/cfe")
            
            # InfCFe
            inf_cfe = ET.SubElement(root, "infCFe")
            inf_cfe.set("Id", f"CFe{cfe['chave_acesso']}")
            inf_cfe.set("versaoDadosEnt", "0.08")
            
            # Ide
            ide = ET.SubElement(inf_cfe, "ide")
            ET.SubElement(ide, "CNPJ").text = self.dados_empresa.get('cnpj', '').replace('.', '').replace('/', '').replace('-', '')
            ET.SubElement(ide, "signAC").text = "SGR-SAT"
            ET.SubElement(ide, "numeroCaixa").text = "001"
            
            # Emit
            emit = ET.SubElement(inf_cfe, "emit")
            ET.SubElement(emit, "CNPJ").text = self.dados_empresa.get('cnpj', '').replace('.', '').replace('/', '').replace('-', '')
            ET.SubElement(emit, "IE").text = self.dados_empresa.get('inscricao_estadual', '').replace('.', '').replace('-', '')
            ET.SubElement(emit, "indRatISSQN").text = "N"
            
            # Dest
            dest = ET.SubElement(inf_cfe, "dest")
            ET.SubElement(dest, "CNPJ").text = ""
            ET.SubElement(dest, "xNome").text = "Consumidor Final"
            
            # Det
            det = ET.SubElement(inf_cfe, "det")
            det.set("nItem", "1")
            
            prod = ET.SubElement(det, "prod")
            ET.SubElement(prod, "cProd").text = "001"
            ET.SubElement(prod, "xProd").text = "Produto"
            ET.SubElement(prod, "NCM").text = "00000000"
            ET.SubElement(prod, "CFOP").text = "5102"
            ET.SubElement(prod, "uCom").text = "UN"
            ET.SubElement(prod, "qCom").text = "1"
            ET.SubElement(prod, "vUnCom").text = str(cfe['total'])
            ET.SubElement(prod, "vProd").text = str(cfe['total'])
            
            # Total
            total = ET.SubElement(inf_cfe, "total")
            ET.SubElement(total, "vCFe").text = str(cfe['total'])
            ET.SubElement(total, "vCFeLei12741").text = str(cfe['total'])
            
            # PGTO
            pgto = ET.SubElement(inf_cfe, "pgto")
            mp = ET.SubElement(pgto, "MP")
            ET.SubElement(mp, "cMP").text = "01"  # Dinheiro
            ET.SubElement(mp, "vMP").text = str(cfe['total'])
            
            # Informações adicionais
            inf_adic = ET.SubElement(inf_cfe, "infAdic")
            ET.SubElement(inf_adic, "infCpl").text = "CF-e gerado pelo sistema"
            
            # Salvar XML
            xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                f.write(xml_str)
                
        except Exception as e:
            print(f"Erro ao gerar XML CF-e: {e}")

def main():
    # Ocultar a janela do CMD
    if sys.platform.startswith('win'):
        try:
            ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
        except:
            pass
    
    root = tk.Tk()
    app = SistemaNotaFiscalMelhorado(root)
    root.mainloop()

if __name__ == "__main__":
    main()
