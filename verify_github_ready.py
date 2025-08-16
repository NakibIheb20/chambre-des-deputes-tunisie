"""
Script de vérification finale pour GitHub
Vérifie que tout est prêt pour la publication
"""
import os
import sys
from pathlib import Path

def check_file_exists(file_path, description):
    """Vérifie qu'un fichier existe"""
    if os.path.exists(file_path):
        print(f"   ✅ {description}")
        return True
    else:
        print(f"   ❌ {description} - MANQUANT: {file_path}")
        return False

def check_directory_structure():
    """Vérifie la structure des dossiers"""
    print("📁 Vérification de la structure des dossiers...")
    
    required_dirs = [
        ("src", "Code source principal"),
        ("src/modules", "Modules métier"),
        ("src/database", "Gestionnaires de base"),
        ("src/ui", "Interfaces utilisateur"),
        ("config", "Configuration"),
        ("docker", "Configuration Docker"),
        ("scripts", "Scripts de lancement"),
        ("docs", "Documentation"),
        ("tests", "Tests"),
        ("assets", "Ressources"),
        (".github", "Configuration GitHub"),
        (".github/workflows", "GitHub Actions"),
    ]
    
    all_good = True
    for dir_path, description in required_dirs:
        if os.path.exists(dir_path):
            print(f"   ✅ {description} ({dir_path}/)")
        else:
            print(f"   ❌ {description} - MANQUANT: {dir_path}/")
            all_good = False
    
    return all_good

def check_essential_files():
    """Vérifie les fichiers essentiels"""
    print("\n📄 Vérification des fichiers essentiels...")
    
    essential_files = [
        ("README_GITHUB.md", "README principal pour GitHub"),
        ("main.py", "Lanceur principal"),
        ("requirements.txt", "Dépendances Python"),
        (".gitignore", "Fichiers à ignorer"),
        ("LICENSE", "Licence MIT"),
        ("setup.py", "Configuration d'installation"),
        ("CONTRIBUTING.md", "Guide de contribution"),
    ]
    
    all_good = True
    for file_path, description in essential_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_source_files():
    """Vérifie les fichiers source"""
    print("\n🐍 Vérification des fichiers source...")
    
    source_files = [
        ("src/main_application.py", "Application principale"),
        ("src/database/database_manager.py", "Gestionnaire de base"),
        ("src/ui/base_window.py", "Interface de base"),
        ("src/modules/depute_module.py", "Module députés"),
        ("src/modules/fonctionnaire_module.py", "Module fonctionnaires"),
        ("src/modules/commission_module.py", "Module commissions"),
        ("src/modules/activite_module.py", "Module activités"),
        ("config/config.py", "Configuration"),
    ]
    
    all_good = True
    for file_path, description in source_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_scripts():
    """Vérifie les scripts"""
    print("\n🔧 Vérification des scripts...")
    
    script_files = [
        ("scripts/run_app.py", "Lanceur interactif"),
        ("scripts/database_selector.py", "Sélecteur de base"),
        ("scripts/check_status.py", "Vérification statut"),
        ("scripts/run_with_postgresql.bat", "Lancement PostgreSQL"),
        ("scripts/run_with_sqlite.bat", "Lancement SQLite"),
    ]
    
    all_good = True
    for file_path, description in script_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_docker_files():
    """Vérifie les fichiers Docker"""
    print("\n🐳 Vérification des fichiers Docker...")
    
    docker_files = [
        ("docker/docker-compose-simple.yml", "Docker Compose simple"),
        ("docker/init_db", "Scripts d'initialisation DB"),
    ]
    
    all_good = True
    for file_path, description in docker_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_documentation():
    """Vérifie la documentation"""
    print("\n📚 Vérification de la documentation...")
    
    doc_files = [
        ("docs/GUIDE_UTILISATION.md", "Guide d'utilisation"),
        ("docs/DOCKER_SQLITE_GUIDE.md", "Guide Docker/SQLite"),
        ("docs/POSTGRESQL_SUCCESS.md", "Guide PostgreSQL"),
        ("GITHUB_SETUP.md", "Guide GitHub"),
    ]
    
    all_good = True
    for file_path, description in doc_files:
        if not check_file_exists(file_path, description):
            all_good = False
    
    return all_good

def check_github_config():
    """Vérifie la configuration GitHub"""
    print("\n⚙️ Vérification de la configuration GitHub...")
    
    github_files = [
        (".github/workflows/ci.yml", "Pipeline CI/CD"),
        (".github/ISSUE_TEMPLATE", "Templates d'issues (optionnel)"),
    ]
    
    all_good = True
    for file_path, description in github_files:
        exists = os.path.exists(file_path)
        if "optionnel" in description:
            status = "✅" if exists else "⚠️"
            print(f"   {status} {description}")
        else:
            if not check_file_exists(file_path, description):
                all_good = False
    
    return all_good

def test_imports():
    """Teste les imports principaux"""
    print("\n🧪 Test des imports...")
    
    try:
        # Ajouter le répertoire racine au path
        sys.path.insert(0, os.getcwd())
        
        # Test imports principaux
        from src.database.database_manager import DatabaseManager
        print("   ✅ Import DatabaseManager")
        
        from config.config import Config
        print("   ✅ Import Config")
        
        from src.main_application import MainApplication
        print("   ✅ Import MainApplication")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Erreur d'import: {e}")
        return False
    except Exception as e:
        print(f"   ❌ Erreur: {e}")
        return False

def test_database_connection():
    """Teste la connexion à la base de données"""
    print("\n🗄️ Test de connexion base de données...")
    
    try:
        # Test SQLite
        os.environ['DB_TYPE'] = 'sqlite'
        from src.database.database_manager import DatabaseManager
        
        db = DatabaseManager()
        if db.test_connection():
            print("   ✅ Connexion SQLite")
            return True
        else:
            print("   ❌ Échec connexion SQLite")
            return False
            
    except Exception as e:
        print(f"   ❌ Erreur test base: {e}")
        return False

def check_file_sizes():
    """Vérifie les tailles de fichiers"""
    print("\n📊 Vérification des tailles de fichiers...")
    
    large_files = []
    total_size = 0
    
    for root, dirs, files in os.walk('.'):
        # Ignorer certains dossiers
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
        
        for file in files:
            if file.endswith(('.py', '.md', '.txt', '.yml', '.yaml', '.bat')):
                file_path = os.path.join(root, file)
                size = os.path.getsize(file_path)
                total_size += size
                
                if size > 100000:  # > 100KB
                    large_files.append((file_path, size))
    
    print(f"   📁 Taille totale du projet: {total_size / 1024:.1f} KB")
    
    if large_files:
        print("   ⚠️ Fichiers volumineux détectés:")
        for file_path, size in large_files:
            print(f"      - {file_path}: {size / 1024:.1f} KB")
    else:
        print("   ✅ Aucun fichier volumineux détecté")
    
    return len(large_files) == 0

def generate_summary():
    """Génère un résumé du projet"""
    print("\n📋 Résumé du projet...")
    
    # Compter les fichiers
    py_files = 0
    md_files = 0
    other_files = 0
    
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != '__pycache__']
        
        for file in files:
            if file.endswith('.py'):
                py_files += 1
            elif file.endswith('.md'):
                md_files += 1
            else:
                other_files += 1
    
    print(f"   🐍 Fichiers Python: {py_files}")
    print(f"   📚 Fichiers Markdown: {md_files}")
    print(f"   📄 Autres fichiers: {other_files}")
    print(f"   📁 Total: {py_files + md_files + other_files} fichiers")

def main():
    """Fonction principale de vérification"""
    print("🔍 VÉRIFICATION FINALE POUR GITHUB")
    print("=" * 50)
    
    checks = [
        check_directory_structure(),
        check_essential_files(),
        check_source_files(),
        check_scripts(),
        check_docker_files(),
        check_documentation(),
        check_github_config(),
        test_imports(),
        test_database_connection(),
        check_file_sizes(),
    ]
    
    generate_summary()
    
    print("\n" + "=" * 50)
    print("📊 RÉSULTAT FINAL")
    print("=" * 50)
    
    passed = sum(checks)
    total = len(checks)
    
    if passed == total:
        print("🎉 SUCCÈS COMPLET !")
        print(f"✅ {passed}/{total} vérifications réussies")
        print("\n🚀 VOTRE PROJET EST PRÊT POUR GITHUB !")
        print("\n📋 Prochaines étapes :")
        print("   1. git init")
        print("   2. git add .")
        print("   3. git commit -m 'feat: initial commit'")
        print("   4. Créer repository sur GitHub")
        print("   5. git remote add origin <URL>")
        print("   6. git push -u origin main")
        
    else:
        print("⚠️ VÉRIFICATIONS INCOMPLÈTES")
        print(f"✅ {passed}/{total} vérifications réussies")
        print(f"❌ {total - passed} problèmes à corriger")
        print("\n💡 Corrigez les problèmes ci-dessus avant publication")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)