@echo off
title Chambre des Députés - Application avec SQLite
cls
echo.
echo ================================================
echo    CHAMBRE DES DÉPUTÉS - SQLITE
echo ================================================
echo.

cd /d "%~dp0"

echo 📁 Configuration de l'application pour SQLite...
set DB_TYPE=sqlite

echo 🚀 Lancement de l'application...
echo 💡 L'interface va s'ouvrir - NE FERMEZ PAS cette fenêtre
echo 🖱️ Fermez la fenêtre de l'application pour quitter
echo.

python run_app.py

echo.
echo 👋 Au revoir !
pause