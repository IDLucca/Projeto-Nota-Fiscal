@echo off
chcp 65001 >nul
title Sistema de Nota Fiscal - Padaria Quero Mais
echo ========================================
echo 🥖 SISTEMA DE NOTA FISCAL
echo ========================================
echo.
echo 🚀 Iniciando sistema...
echo.
echo 💡 Credenciais: admin / admin123
echo.
echo 🔧 Aguarde enquanto o sistema carrega...
echo.

REM Executar o sistema
python -c "import tkinter as tk; import sistema_nota_fiscal_melhorado; root = tk.Tk(); root.title('Sistema de Nota Fiscal - Padaria Quero Mais'); root.geometry('1200x800'); app = sistema_nota_fiscal_melhorado.SistemaNotaFiscalMelhorado(root); root.mainloop()"

echo.
echo 📋 Sistema finalizado.
pause

