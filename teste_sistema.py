#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import traceback

try:
    print("Iniciando teste do sistema...")
    
    # Testar importações
    print("Testando importações...")
    import tkinter as tk
    print("✓ Tkinter importado com sucesso")
    
    from reportlab.lib.pagesizes import A4
    print("✓ ReportLab importado com sucesso")
    
    import qrcode
    print("✓ QR Code importado com sucesso")
    
    from PIL import Image as PILImage, ImageTk
    print("✓ PIL importado com sucesso")
    
    print("\nTodas as importações funcionaram!")
    
    # Testar criação da janela
    print("\nTestando criação da janela...")
    root = tk.Tk()
    root.title("Teste - Sistema de Nota Fiscal")
    root.geometry("400x300")
    
    label = tk.Label(root, text="Sistema funcionando!", font=("Arial", 16))
    label.pack(pady=50)
    
    print("✓ Janela criada com sucesso")
    print("✓ Sistema está funcionando!")
    
    # Manter janela aberta por alguns segundos
    root.after(3000, root.destroy)
    root.mainloop()
    
    print("✓ Teste concluído com sucesso!")
    
except Exception as e:
    print(f"\n❌ ERRO: {e}")
    print("\nTraceback completo:")
    traceback.print_exc()
    sys.exit(1)
