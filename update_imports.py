"""
Script de mise à jour des imports pour la nouvelle structure
"""
import os
import re

def update_file_imports(file_path, import_mappings):
    """Met à jour les imports dans un fichier"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Appliquer les mappings d'imports
        for old_import, new_import in import_mappings.items():
            content = content.replace(old_import, new_import)
        
        # Sauvegarder si des changements ont été faits
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
        
    except Exception as e:
        print(f"   ❌ Erreur pour {file_path}: {e}")
        return False

def update_all_imports():
    """Met à jour tous les imports dans le projet"""
    
    # Mappings des imports à mettre à jour
    import_mappings = {
        # Imports de base
        'from database_manager_multi import': 'from src.database.database_manager import',
        'from config import': 'from config.config import',
        'from base_window import': 'from src.ui.base_window import',
        'from main_application import': 'from src.main_application import',
        
        # Imports des modules
        'import database_manager_multi': 'import src.database.database_manager as database_manager_multi',
        'import config': 'import config.config as config',
        'import base_window': 'import src.ui.base_window as base_window',
        'import main_application': 'import src.main_application as main_application',
    }
    
    # Fichiers à mettre à jour avec leurs mappings spécifiques
    files_to_update = {
        'src/main_application.py': {
            'from database_manager_multi import DatabaseManager': 'from src.database.database_manager import DatabaseManager',
            'from config import Config': 'from config.config import Config',
        },
        
        'src/ui/base_window.py': {
            'from database_manager_multi import BaseRepository': 'from src.database.database_manager import BaseRepository',
            'from config import Config': 'from config.config import Config',
        },
        
        'src/modules/depute_module.py': {
            'from database_manager_multi import DeputeRepository': 'from src.database.database_manager import DeputeRepository',
            'from config import Config': 'from config.config import Config',
            'from base_window import BaseWindow, ModernButton': 'from src.ui.base_window import BaseWindow, ModernButton',
        },
        
        'src/modules/fonctionnaire_module.py': {
            'from database_manager_multi import FonctionnaireRepository': 'from src.database.database_manager import FonctionnaireRepository',
            'from config import Config': 'from config.config import Config',
            'from base_window import BaseWindow, ModernButton': 'from src.ui.base_window import BaseWindow, ModernButton',
        },
        
        'src/modules/commission_module.py': {
            'from database_manager_multi import CommissionRepository': 'from src.database.database_manager import CommissionRepository',
            'from config import Config': 'from config.config import Config',
            'from base_window import BaseWindow, ModernButton': 'from src.ui.base_window import BaseWindow, ModernButton',
        },
        
        'src/modules/activite_module.py': {
            'from database_manager_multi import ActiviteRepository': 'from src.database.database_manager import ActiviteRepository',
            'from config import Config': 'from config.config import Config',
            'from base_window import BaseWindow, ModernButton': 'from src.ui.base_window import BaseWindow, ModernButton',
        },
        
        'scripts/run_app.py': {
            'from main_application import MainApplication': 'from src.main_application import MainApplication',
            'from database_manager_multi import DatabaseManager': 'from src.database.database_manager import DatabaseManager',
        },
        
        'scripts/launch_clean.py': {
            'from main_application import main as run_app': 'from src.main_application import main as run_app',
        },
        
        'scripts/database_selector.py': {
            'from database_manager_multi import DatabaseManager': 'from src.database.database_manager import DatabaseManager',
            'from config import Config': 'from config.config import Config',
        },
        
        'scripts/check_status.py': {
            'from database_manager_multi import DatabaseManager': 'from src.database.database_manager import DatabaseManager',
            'from config import Config': 'from config.config import Config',
        },
        
        'scripts/final_test.py': {
            'from database_manager_multi import DatabaseManager': 'from src.database.database_manager import DatabaseManager',
            'from config import Config': 'from config.config import Config',
        },
    }
    
    print("🔄 Mise à jour des imports...")
    updated_files = []
    
    for file_path, mappings in files_to_update.items():
        if os.path.exists(file_path):
            if update_file_imports(file_path, mappings):
                updated_files.append(file_path)
                print(f"   ✅ {file_path}")
            else:
                print(f"   ℹ️ {file_path} (aucun changement)")
        else:
            print(f"   ⚠️ {file_path} (fichier non trouvé)")
    
    return updated_files

def create_main_launcher():
    """Crée un lanceur principal à la racine"""
    launcher_content = '''#!/usr/bin/env python3
"""
Lanceur principal pour l'application Chambre des Députés
"""
import sys
import os

# Ajouter le répertoire racine au path Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    from scripts.run_app import main
    main()
'''
    
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(launcher_content)
    
    print("   ✅ main.py (lanceur principal)")

def create_setup_py():
    """Crée un fichier setup.py pour l'installation"""
    setup_content = '''from setuptools import setup, find_packages

with open("README_GITHUB.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="chambre-des-deputes",
    version="2.0.0",
    author="Équipe de Développement",
    author_email="dev@chambre-deputes.gn",
    description="Système de gestion moderne pour la Chambre des Députés de Guinée",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/votre-username/chambre-des-deputes",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Government",
        "Topic :: Office/Business :: Government",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "chambre-des-deputes=scripts.run_app:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.yml", "*.yaml", "*.sql"],
    },
)
'''
    
    with open('setup.py', 'w', encoding='utf-8') as f:
        f.write(setup_content)
    
    print("   ✅ setup.py")

def main():
    """Fonction principale"""
    print("🔄 MISE À JOUR DES IMPORTS POUR GITHUB")
    print("=" * 50)
    
    # Mettre à jour les imports
    updated_files = update_all_imports()
    
    print(f"\n📦 Création des fichiers additionnels...")
    
    # Créer le lanceur principal
    create_main_launcher()
    
    # Créer setup.py
    create_setup_py()
    
    print(f"\n✅ Mise à jour terminée !")
    print(f"   📁 {len(updated_files)} fichiers mis à jour")
    print(f"   📄 2 fichiers créés")
    
    print(f"\n🧪 Test recommandé :")
    print(f"   python main.py")

if __name__ == "__main__":
    main()