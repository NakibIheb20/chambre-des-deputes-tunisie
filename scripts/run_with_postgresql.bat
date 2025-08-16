@echo off
title Chambre des Députés - Application avec PostgreSQL
cls
echo.
echo ================================================
echo    CHAMBRE DES DÉPUTÉS - POSTGRESQL
echo ================================================
echo.

cd /d "%~dp0"

echo 🐳 Vérification de PostgreSQL Docker...
docker ps --filter "name=chambre_deputes_db" --format "table {{.Names}}\t{{.Status}}" | findstr chambre_deputes_db >nul
if errorlevel 1 (
    echo ⚠️ PostgreSQL n'est pas démarré
    echo 🚀 Démarrage automatique...
    docker compose -f docker-compose-simple.yml up -d
    if errorlevel 1 (
        echo ❌ Erreur lors du démarrage de PostgreSQL
        echo 💡 Vérifiez que Docker Desktop est démarré
        pause
        exit /b 1
    )
    echo ⏳ Attente que PostgreSQL soit prêt...
    :wait_loop
    docker exec chambre_deputes_db pg_isready -U admin_chambre -d chambre_des_deputes >nul 2>&1
    if errorlevel 1 (
        timeout /t 2 >nul
        goto wait_loop
    )
)

echo ✅ PostgreSQL est opérationnel
echo.

echo 🎯 Configuration de l'application pour PostgreSQL...
set DB_TYPE=postgresql

echo 🚀 Lancement de l'application...
echo 💡 L'interface va s'ouvrir - NE FERMEZ PAS cette fenêtre
echo 🖱️ Fermez la fenêtre de l'application pour quitter
echo.

python run_app.py

echo.
echo 💡 Voulez-vous arrêter PostgreSQL ? (o/N)
set /p choice="Votre choix: "
if /i "%choice%"=="o" (
    echo 🛑 Arrêt de PostgreSQL...
    docker compose -f docker-compose-simple.yml down
    echo ✅ PostgreSQL arrêté
)

echo.
echo 👋 Au revoir !
pause