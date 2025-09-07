o
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import traceback
import tkinter as tk
from tkinter import messagebox

def main():
    try:
        print("🚀 Iniciando Sistema de Nota Fiscal - Padaria Quero Mais")
        print("=" * 60)
        
        # Verificar se o arquivo existe
        arquivo_sistema = "sistema_nota_fiscal_melhorado.py"
        if not os.path.exists(arquivo_sistema):
            print(f"❌ Erro: Arquivo {arquivo_sistema} não encontrado!")
            return
        
        print(f"✓ Arquivo {arquivo_sistema} encontrado")
        
        # Importar o módulo
        print("📦 Importando módulo do sistema...")
        import sistema_nota_fiscal_melhorado
        
        print("✓ Módulo importado com sucesso")
        
        # Criar janela principal
        print("🪟 Criando interface gráfica...")
        root = tk.Tk()
        root.title("Sistema de Nota Fiscal - Padaria Quero Mais")
        root.geometry("1200x800")
        
        # Configurar para centralizar na tela
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
        y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
        root.geometry(f"+{x}+{y}")
        
        print("✓ Interface gráfica criada")
        
        # Criar aplicação
        print("🔧 Inicializando aplicação...")
        app = sistema_nota_fiscal_melhorado.SistemaNotaFiscalMelhorado(root)
        
        print("✅ Sistema iniciado com sucesso!")
        print("🎯 Interface gráfica aberta - use o sistema!")
        
        # Configurar para fechar corretamente
        def on_closing():
            if messagebox.askokcancel("Sair", "Deseja realmente sair do sistema?"):
                root.destroy()
                print("👋 Sistema finalizado pelo usuário")
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        # Iniciar loop principal
        root.mainloop()
        
    except Exception as e:
        print(f"\n❌ ERRO ao iniciar o sistema: {e}")
        print("\nTraceback completo:")
        traceback.print_exc()
        
        print("\n🔧 Tentando modo de recuperação...")
        try:
            # Modo de recuperação
            root = tk.Tk()
            root.title("Erro - Sistema de Nota Fiscal")
            root.geometry("600x400")
            
            # Centralizar
            root.update_idletasks()
            x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
            y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
            root.geometry(f"+{x}+{y}")
            
            # Frame de erro
            error_frame = tk.Frame(root, bg='#ffebee')
            error_frame.pack(expand=True, fill='both', padx=20, pady=20)
            
            # Título do erro
            error_title = tk.Label(error_frame, 
                                 text="❌ Erro ao Iniciar Sistema", 
                                 font=("Arial", 16, "bold"), 
                                 fg="#c62828",
                                 bg='#ffebee')
            error_title.pack(pady=(0, 20))
            
            # Mensagem de erro
            error_msg = tk.Label(error_frame, 
                               text=f"Ocorreu um erro ao iniciar o sistema:\n\n{e}", 
                               font=("Arial", 12), 
                               fg="#333",
                               bg='#ffebee',
                               justify='left')
            error_msg.pack(pady=(0, 20))
            
            # Botões de ação
            btn_frame = tk.Frame(error_frame, bg='#ffebee')
            btn_frame.pack(pady=20)
            
            # Botão para tentar novamente
            retry_btn = tk.Button(btn_frame, 
                                text="🔄 Tentar Novamente", 
                                command=lambda: root.destroy(),
                                font=("Arial", 12, "bold"),
                                bg="#4caf50",
                                fg="white",
                                relief="flat",
                                padx=20,
                                pady=10)
            retry_btn.pack(side='left', padx=10)
            
            # Botão para sair
            exit_btn = tk.Button(btn_frame, 
                               text="🚪 Sair", 
                               command=root.destroy,
                               font=("Arial", 12, "bold"),
                               bg="#f44336",
                               fg="white",
                               relief="flat",
                               padx=20,
                               pady=10)
            exit_btn.pack(side='left', padx=10)
            
            root.mainloop()
            
        except Exception as e2:
            print(f"❌ Erro no modo de recuperação: {e2}")
            input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()
