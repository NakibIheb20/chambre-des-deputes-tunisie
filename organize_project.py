"""
Script d'organisation du projet pour GitHub
Crée une structure propre et professionnelle
"""
import os
import shutil
from pathlib import Path

def create_directory_structure():
    """Crée la structure de dossiers pour GitHub"""
    
    # Structure des dossiers
    directories = [
        "src",                    # Code source principal
        "src/modules",           # Modules de l'application
        "src/database",          # Gestionnaires de base de données
        "src/ui",               # Interfaces utilisateur
        "src/utils",            # Utilitaires
        "config",               # Fichiers de configuration
        "docker",               # Configuration Docker
        "scripts",              # Scripts de lancement et utilitaires
        "docs",                 # Documentation
        "tests",                # Tests (pour le futur)
        "data",                 # Données d'exemple
        "assets",               # Ressources (images, icons, etc.)
        ".github",              # Configuration GitHub
        ".github/workflows",    # GitHub Actions (optionnel)
    ]
    
    print("📁 Création de la structure de dossiers...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"   ✅ {directory}/")
    
    return directories

def organize_files():
    """Organise les fichiers existants dans la nouvelle structure"""
    
    # Mapping des fichiers vers leurs nouveaux emplacements
    file_mappings = {
        # Code source principal
        "main_application.py": "src/main_application.py",
        "base_window.py": "src/ui/base_window.py",
        "database_manager_multi.py": "src/database/database_manager.py",
        "config.py": "config/config.py",
        
        # Modules de l'application
        "depute_improved.py": "src/modules/depute_module.py",
        "fonctionnaire_improved.py": "src/modules/fonctionnaire_module.py",
        "commission_improved.py": "src/modules/commission_module.py",
        "activite_improved.py": "src/modules/activite_module.py",
        
        # Scripts et utilitaires
        "run_app.py": "scripts/run_app.py",
        "launch_clean.py": "scripts/launch_clean.py",
        "database_selector.py": "scripts/database_selector.py",
        "docker_setup.py": "scripts/docker_setup.py",
        "check_status.py": "scripts/check_status.py",
        "final_test.py": "scripts/final_test.py",
        
        # Scripts batch
        "run_with_postgresql.bat": "scripts/run_with_postgresql.bat",
        "run_with_sqlite.bat": "scripts/run_with_sqlite.bat",
        "start_postgresql.bat": "scripts/start_postgresql.bat",
        "stop_postgresql.bat": "scripts/stop_postgresql.bat",
        "run_application.bat": "scripts/run_application.bat",
        
        # Configuration Docker
        "docker-compose.yml": "docker/docker-compose.yml",
        "docker-compose-simple.yml": "docker/docker-compose-simple.yml",
        
        # Documentation
        "README.md": "docs/README.md",
        "GUIDE_UTILISATION.md": "docs/GUIDE_UTILISATION.md",
        "DOCKER_SQLITE_GUIDE.md": "docs/DOCKER_SQLITE_GUIDE.md",
        "POSTGRESQL_SUCCESS.md": "docs/POSTGRESQL_SUCCESS.md",
        "PROJECT_SUMMARY.md": "docs/PROJECT_SUMMARY.md",
        "SUCCESS_SUMMARY.md": "docs/SUCCESS_SUMMARY.md",
    }
    
    print("\n📦 Organisation des fichiers...")
    moved_files = []
    
    for old_path, new_path in file_mappings.items():
        if os.path.exists(old_path):
            try:
                # Créer le dossier de destination si nécessaire
                os.makedirs(os.path.dirname(new_path), exist_ok=True)
                
                # Déplacer le fichier
                shutil.move(old_path, new_path)
                moved_files.append((old_path, new_path))
                print(f"   ✅ {old_path} → {new_path}")
            except Exception as e:
                print(f"   ⚠️ Erreur pour {old_path}: {e}")
        else:
            print(f"   ⚠️ Fichier non trouvé: {old_path}")
    
    return moved_files

def create_init_files():
    """Crée les fichiers __init__.py pour les packages Python"""
    
    init_files = [
        "src/__init__.py",
        "src/modules/__init__.py",
        "src/database/__init__.py",
        "src/ui/__init__.py",
        "src/utils/__init__.py",
    ]
    
    print("\n🐍 Création des fichiers __init__.py...")
    for init_file in init_files:
        with open(init_file, 'w', encoding='utf-8') as f:
            f.write('"""Package initialization file"""\n')
        print(f"   ✅ {init_file}")

def move_docker_init():
    """Déplace le dossier init_db vers docker/"""
    if os.path.exists("init_db"):
        try:
            if os.path.exists("docker/init_db"):
                shutil.rmtree("docker/init_db")
            shutil.move("init_db", "docker/init_db")
            print("   ✅ init_db/ → docker/init_db/")
        except Exception as e:
            print(f"   ⚠️ Erreur pour init_db: {e}")

def main():
    """Fonction principale d'organisation"""
    print("🗂️ ORGANISATION DU PROJET POUR GITHUB")
    print("=" * 50)
    
    # Créer la structure
    create_directory_structure()
    
    # Organiser les fichiers
    organize_files()
    
    # Créer les __init__.py
    create_init_files()
    
    # Déplacer init_db
    move_docker_init()
    
    print("\n✅ Organisation terminée !")
    print("\n📋 Prochaines étapes :")
    print("   1. Vérifiez que tous les fichiers sont bien placés")
    print("   2. Mettez à jour les imports dans les fichiers")
    print("   3. Testez l'application")
    print("   4. Créez le repository GitHub")

if __name__ == "__main__":
    main()