@echo off
title Chambre des Députés - Système de Gestion
cls
echo.
echo ================================================
echo    SYSTÈME DE GESTION - CHAMBRE DES DÉPUTÉS
echo ================================================
echo.
echo 🚀 Lancement de l'application...
echo.

cd /d "%~dp0"
python launch_clean.py

if errorlevel 1 (
    echo.
    echo ❌ Erreur lors du lancement
    echo.
    echo 💡 Solutions possibles:
    echo    1. Installer PyQt5: pip install PyQt5==5.15.9
    echo    2. Vérifier la configuration dans config.py
    echo    3. S'assurer que PostgreSQL est démarré
    echo.
    pause
) else (
    echo.
    echo ✅ Application fermée normalement
    timeout /t 3 >nul
)