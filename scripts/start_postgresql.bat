@echo off
title Chambre des Députés - PostgreSQL Docker
cls
echo.
echo ================================================
echo    POSTGRESQL DOCKER - CHAMBRE DES DÉPUTÉS
echo ================================================
echo.

echo 🐳 Démarrage de PostgreSQL avec Docker...
echo.

cd /d "%~dp0"

REM Démarrer PostgreSQL si pas déjà démarré
docker compose -f docker-compose-simple.yml up -d

if errorlevel 1 (
    echo ❌ Erreur lors du démarrage de PostgreSQL
    echo 💡 Vérifiez que Docker Desktop est démarré
    pause
    exit /b 1
)

echo ✅ PostgreSQL démarré!
echo.

echo ⏳ Attente que PostgreSQL soit prêt...
:wait_loop
docker exec chambre_deputes_db pg_isready -U admin_chambre -d chambre_des_deputes >nul 2>&1
if errorlevel 1 (
    timeout /t 2 >nul
    goto wait_loop
)

echo ✅ PostgreSQL est prêt!
echo.

echo 📋 Informations de connexion:
echo    Host: localhost
echo    Port: 5432
echo    Database: chambre_des_deputes
echo    User: admin_chambre
echo    Password: chambre_secure_2024
echo.

echo 🚀 Configuration de l'application...
set DB_TYPE=postgresql

echo ✅ Application configurée pour PostgreSQL
echo.

echo 🎯 Lancement de l'application...
python launch_clean.py

if errorlevel 1 (
    echo.
    echo ❌ Erreur lors du lancement de l'application
    echo 💡 Vérifiez que les dépendances sont installées
    echo.
    pause
) else (
    echo.
    echo ✅ Application fermée normalement
)

echo.
echo 💡 Pour arrêter PostgreSQL:
echo    docker compose -f docker-compose-simple.yml down
echo.
pause