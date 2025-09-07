#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import messagebox

def main():
    print("🧪 Teste simples do sistema...")
    
    # Criar janela
    root = tk.Tk()
    root.title("Teste - Sistema de Nota Fiscal")
    root.geometry("400x300")
    
    # Centralizar
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    # Criar interface simples
    frame = tk.Frame(root, bg='#f0f0f0')
    frame.pack(expand=True, fill='both', padx=20, pady=20)
    
    # Título
    titulo = tk.Label(frame, 
                     text="🥖 PADARIA QUERO MAIS", 
                     font=("Arial", 18, "bold"),
                     bg='#f0f0f0',
                     fg='#2c3e50')
    titulo.pack(pady=(0, 20))
    
    # Subtítulo
    subtitulo = tk.Label(frame, 
                        text="Sistema de Nota Fiscal", 
                        font=("Arial", 14),
                        bg='#f0f0f0',
                        fg='#34495e')
    subtitulo.pack(pady=(0, 30))
    
    # Botão de teste
    btn_teste = tk.Button(frame, 
                          text="🧪 Testar Sistema", 
                          font=("Arial", 12, "bold"),
                          bg="#3498db",
                          fg="white",
                          relief="flat",
                          padx=20,
                          pady=10,
                          command=lambda: messagebox.showinfo("Teste", "Sistema funcionando!"))
    btn_teste.pack(pady=(0, 20))
    
    # Botão para sair
    btn_sair = tk.Button(frame, 
                         text="🚪 Sair", 
                         font=("Arial", 12),
                         bg="#e74c3c",
                         fg="white",
                         relief="flat",
                         padx=20,
                         pady=10,
                         command=root.destroy)
    btn_sair.pack()
    
    print("✅ Interface de teste criada")
    print("🎯 Use a interface para testar o sistema")
    
    # Configurar para fechar corretamente
    def on_closing():
        print("👋 Teste finalizado")
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Iniciar loop
    root.mainloop()

if __name__ == "__main__":
    main()
