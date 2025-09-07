#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
import sistema_nota_fiscal_melhorado

def main():
    print("🚀 Iniciando Sistema de Nota Fiscal...")
    
    # Criar janela principal
    root = tk.Tk()
    root.title("Sistema de Nota Fiscal - Padaria Quero Mais")
    
    # Configurar tamanho e posição
    root.geometry("1200x800")
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    print("✅ Interface gráfica criada")
    
    try:
        # Criar aplicação
        app = sistema_nota_fiscal_melhorado.SistemaNotaFiscalMelhorado(root)
        print("✅ Aplicação inicializada com sucesso!")
        
        # Configurar para fechar corretamente
        def on_closing():
            print("👋 Sistema sendo fechado...")
            root.destroy()
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        print("🎯 Sistema rodando - use a interface gráfica!")
        print("💡 Credenciais: admin / admin123")
        
        # Iniciar loop principal
        root.mainloop()
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        
        # Mostrar erro na interface
        for widget in root.winfo_children():
            widget.destroy()
        
        error_label = tk.Label(root, 
                             text=f"Erro ao inicializar sistema:\n{e}", 
                             font=("Arial", 14), 
                             fg="red")
        error_label.pack(expand=True)
        
        root.mainloop()

if __name__ == "__main__":
    main()
