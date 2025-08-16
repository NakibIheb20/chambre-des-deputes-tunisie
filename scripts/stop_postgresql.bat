@echo off
title Arrêt PostgreSQL Docker
cls
echo.
echo ================================================
echo    ARRÊT POSTGRESQL DOCKER
echo ================================================
echo.

cd /d "%~dp0"

echo 🛑 Arrêt de PostgreSQL...
docker compose -f docker-compose-simple.yml down

if errorlevel 1 (
    echo ❌ Erreur lors de l'arrêt
) else (
    echo ✅ PostgreSQL arrêté avec succès
)

echo.
echo 📊 État des containers:
docker ps -a --filter "name=chambre_deputes_db"

echo.
pause