#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import traceback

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
        
        # Importar e executar o sistema
        print("📦 Importando módulo do sistema...")
        
        # Executar o sistema
        exec(open(arquivo_sistema, encoding='utf-8').read())
        
        print("✅ Sistema iniciado com sucesso!")
        
    except Exception as e:
        print(f"\n❌ ERRO ao iniciar o sistema: {e}")
        print("\nTraceback completo:")
        traceback.print_exc()
        
        print("\n🔧 Tentando executar com tratamento de erro...")
        try:
            # Tentar executar de forma mais simples
            import tkinter as tk
            root = tk.Tk()
            root.title("Sistema de Nota Fiscal - Padaria Quero Mais")
            root.geometry("600x400")
            
            # Mensagem de erro
            error_frame = tk.Frame(root)
            error_frame.pack(expand=True, fill='both', padx=20, pady=20)
            
            error_label = tk.Label(error_frame, 
                                 text="Erro ao carregar o sistema completo.\n\nTentando modo de recuperação...", 
                                 font=("Arial", 12), 
                                 fg="red")
            error_label.pack(pady=20)
            
            # Botão para tentar novamente
            retry_btn = tk.Button(error_frame, 
                                text="Tentar Novamente", 
                                command=lambda: root.destroy(),
                                font=("Arial", 12, "bold"))
            retry_btn.pack(pady=10)
            
            root.mainloop()
            
        except Exception as e2:
            print(f"❌ Erro no modo de recuperação: {e2}")
            input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()
