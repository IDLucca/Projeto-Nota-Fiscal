@echo off
chcp 65001 >nul
title Sistema de Nota Fiscal Melhorado - Docker
echo ========================================
echo 🐳 SISTEMA DE NOTA FISCAL - DOCKER
echo ========================================
echo.

echo 🔍 Verificando Docker...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker não está instalado ou não está no PATH
    echo 📥 Baixe e instale o Docker Desktop: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo ✅ Docker encontrado
echo.

echo 🏗️ Construindo imagem do sistema...
docker-compose build

if %errorlevel% neq 0 (
    echo ❌ Erro ao construir a imagem
    pause
    exit /b 1
)

echo ✅ Imagem construída com sucesso
echo.

echo 🚀 Iniciando sistema...
echo 💡 Credenciais: admin / admin123
echo.

docker-compose up

echo.
echo 📋 Sistema finalizado.
pause
