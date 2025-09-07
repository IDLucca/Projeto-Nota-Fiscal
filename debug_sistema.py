#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import traceback
import tkinter as tk

def main():
    try:
        print("🔍 Iniciando debug do sistema...")
        
        # Testar tkinter básico
        print("1. Testando tkinter básico...")
        root = tk.Tk()
        root.title("Debug - Sistema")
        root.geometry("300x200")
        
        label = tk.Label(root, text="Tkinter funcionando!")
        label.pack(pady=50)
        
        print("✓ Tkinter básico funcionando")
        
        # Testar importação do módulo
        print("2. Testando importação do módulo...")
        import sistema_nota_fiscal_melhorado
        print("✓ Módulo importado com sucesso")
        
        # Testar criação da aplicação
        print("3. Testando criação da aplicação...")
        app = sistema_nota_fiscal_melhorado.SistemaNotaFiscalMelhorado(root)
        print("✓ Aplicação criada com sucesso")
        
        # Configurar para fechar
        def on_closing():
            print("👋 Sistema sendo fechado...")
            root.destroy()
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        print("✅ Sistema funcionando perfeitamente!")
        print("🎯 Interface aberta - teste o sistema!")
        
        # Iniciar loop
        root.mainloop()
        
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        print("\nTraceback completo:")
        traceback.print_exc()
        
        # Tentar mostrar erro na interface
        try:
            if 'root' in locals():
                for widget in root.winfo_children():
                    widget.destroy()
                
                error_label = tk.Label(root, 
                                     text=f"Erro:\n{e}", 
                                     font=("Arial", 12), 
                                     fg="red")
                error_label.pack(expand=True)
                
                root.mainloop()
        except:
            print("❌ Não foi possível mostrar erro na interface")
            input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()
