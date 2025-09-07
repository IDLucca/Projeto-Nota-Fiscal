@echo off
chcp 65001 >nul
title Parar Sistema Docker
echo ========================================
echo 🛑 PARANDO SISTEMA DOCKER
echo ========================================
echo.

echo 🛑 Parando containers...
docker-compose down

echo.
echo 🧹 Limpando containers órfãos...
docker-compose down --remove-orphans

echo.
echo ✅ Sistema parado com sucesso!
pause
