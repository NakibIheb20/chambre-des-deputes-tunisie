"""
Script de publication automatique sur GitHub
Guide l'utilisateur étape par étape
"""
import os
import subprocess
import sys

def run_command(command, description):
    """Exécute une commande et affiche le résultat"""
    print(f"\n🔄 {description}...")
    print(f"💻 Commande: {command}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} - Succès")
            if result.stdout.strip():
                print(f"📄 Sortie: {result.stdout.strip()}")
            return True
        else:
            print(f"❌ {description} - Échec")
            if result.stderr.strip():
                print(f"🚨 Erreur: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"❌ Erreur lors de l'exécution: {e}")
        return False

def check_git_installed():
    """Vérifie que Git est installé"""
    return run_command("git --version", "Vérification de Git")

def initialize_git():
    """Initialise le repository Git"""
    if os.path.exists('.git'):
        print("📁 Repository Git déjà initialisé")
        return True
    
    return run_command("git init", "Initialisation du repository Git")

def setup_git_config():
    """Configure Git si nécessaire"""
    print("\n⚙️ Configuration Git...")
    
    # Vérifier la configuration existante
    result = subprocess.run("git config --global user.name", shell=True, capture_output=True, text=True)
    if not result.stdout.strip():
        name = input("📝 Entrez votre nom pour Git: ")
        run_command(f'git config --global user.name "{name}"', "Configuration du nom")
    
    result = subprocess.run("git config --global user.email", shell=True, capture_output=True, text=True)
    if not result.stdout.strip():
        email = input("📧 Entrez votre email pour Git: ")
        run_command(f'git config --global user.email "{email}"', "Configuration de l'email")

def prepare_readme():
    """Prépare le README pour GitHub"""
    if os.path.exists('README_GITHUB.md') and not os.path.exists('README.md'):
        print("\n📄 Préparation du README...")
        try:
            os.rename('README_GITHUB.md', 'README.md')
            print("✅ README_GITHUB.md renommé en README.md")
            return True
        except Exception as e:
            print(f"❌ Erreur lors du renommage: {e}")
            return False
    elif os.path.exists('README.md'):
        print("✅ README.md déjà présent")
        return True
    else:
        print("⚠️ Aucun README trouvé")
        return False

def add_and_commit():
    """Ajoute tous les fichiers et fait le commit initial"""
    print("\n📦 Ajout des fichiers...")
    
    if not run_command("git add .", "Ajout de tous les fichiers"):
        return False
    
    # Vérifier qu'il y a des changements à committer
    result = subprocess.run("git status --porcelain", shell=True, capture_output=True, text=True)
    if not result.stdout.strip():
        print("ℹ️ Aucun changement à committer")
        return True
    
    commit_message = "feat: initial commit - système de gestion chambre des députés v2.0\n\n- Interface moderne unifiée avec PyQt5\n- Support multi-base de données (SQLite/PostgreSQL)\n- Modules CRUD complets (députés, fonctionnaires, commissions, activités)\n- Docker PostgreSQL avec scripts automatiques\n- Documentation complète et guides d'utilisation\n- Architecture modulaire et extensible"
    
    return run_command(f'git commit -m "{commit_message}"', "Commit initial")

def get_github_info():
    """Demande les informations GitHub à l'utilisateur"""
    print("\n🐙 Configuration GitHub")
    print("=" * 30)
    
    username = input("👤 Nom d'utilisateur GitHub: ").strip()
    if not username:
        print("❌ Nom d'utilisateur requis")
        return None, None
    
    print("\n📝 Noms de repository suggérés:")
    print("   1. chambre-des-deputes-guinee")
    print("   2. systeme-gestion-parlement")
    print("   3. chambre-deputes-management")
    print("   4. guinea-parliament-system")
    
    repo_name = input("\n📁 Nom du repository (ou tapez votre choix): ").strip()
    if not repo_name:
        repo_name = "chambre-des-deputes-guinee"
        print(f"📁 Utilisation du nom par défaut: {repo_name}")
    
    return username, repo_name

def add_remote_origin(username, repo_name):
    """Ajoute l'origine remote"""
    remote_url = f"https://github.com/{username}/{repo_name}.git"
    
    # Vérifier si origin existe déjà
    result = subprocess.run("git remote get-url origin", shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"🔗 Remote origin déjà configuré: {result.stdout.strip()}")
        return True
    
    return run_command(f"git remote add origin {remote_url}", f"Ajout de l'origine remote ({remote_url})")

def push_to_github():
    """Pousse vers GitHub"""
    print("\n🚀 Publication sur GitHub...")
    
    # Renommer la branche en main si nécessaire
    run_command("git branch -M main", "Renommage de la branche en main")
    
    # Pousser vers GitHub
    success = run_command("git push -u origin main", "Publication sur GitHub")
    
    if not success:
        print("\n💡 Si c'est votre première fois:")
        print("   1. Créez d'abord le repository sur GitHub.com")
        print("   2. Assurez-vous que le nom correspond exactement")
        print("   3. Configurez votre authentification GitHub")
        print("   4. Relancez ce script")
    
    return success

def create_github_instructions(username, repo_name):
    """Affiche les instructions pour créer le repository sur GitHub"""
    print(f"\n📋 INSTRUCTIONS GITHUB")
    print("=" * 50)
    print("🌐 Allez sur https://github.com/new")
    print(f"📁 Nom du repository: {repo_name}")
    print("📝 Description suggérée:")
    print("   Système de gestion moderne pour la Chambre des Députés de Guinée")
    print("\n⚙️ Configuration:")
    print("   ✅ Public (recommandé) ou Private")
    print("   ❌ NE PAS initialiser avec README")
    print("   ❌ NE PAS ajouter .gitignore")
    print("   ❌ NE PAS ajouter licence")
    print("\n🎯 Cliquez 'Create repository'")
    print(f"\n🔗 URL finale: https://github.com/{username}/{repo_name}")

def final_instructions(username, repo_name):
    """Affiche les instructions finales"""
    repo_url = f"https://github.com/{username}/{repo_name}"
    
    print(f"\n🎉 PUBLICATION RÉUSSIE !")
    print("=" * 50)
    print(f"🔗 Votre repository: {repo_url}")
    print("\n📋 Prochaines étapes recommandées:")
    print("   1. Visitez votre repository sur GitHub")
    print("   2. Ajoutez une description dans 'About'")
    print("   3. Ajoutez des topics (python, pyqt5, postgresql, etc.)")
    print("   4. Créez votre première Release (v2.0.0)")
    print("   5. Ajoutez des captures d'écran dans assets/screenshots/")
    print("\n🌟 N'oubliez pas de:")
    print("   - ⭐ Star votre propre projet")
    print("   - 📢 Partager avec votre équipe")
    print("   - 📸 Ajouter des captures d'écran")
    print("   - 📝 Mettre à jour la documentation si nécessaire")

def main():
    """Fonction principale"""
    print("🚀 PUBLICATION AUTOMATIQUE SUR GITHUB")
    print("=" * 50)
    print("Ce script va vous guider pour publier votre projet sur GitHub")
    print()
    
    # Vérifications préliminaires
    if not check_git_installed():
        print("❌ Git n'est pas installé. Installez Git et relancez ce script.")
        return False
    
    # Configuration Git
    setup_git_config()
    
    # Initialisation Git
    if not initialize_git():
        return False
    
    # Préparation du README
    if not prepare_readme():
        print("⚠️ Continuons sans README...")
    
    # Informations GitHub
    username, repo_name = get_github_info()
    if not username or not repo_name:
        return False
    
    # Instructions pour créer le repository
    create_github_instructions(username, repo_name)
    input("\n⏸️ Appuyez sur Entrée après avoir créé le repository sur GitHub...")
    
    # Ajout et commit
    if not add_and_commit():
        return False
    
    # Configuration remote
    if not add_remote_origin(username, repo_name):
        return False
    
    # Publication
    if push_to_github():
        final_instructions(username, repo_name)
        return True
    else:
        print("\n❌ Échec de la publication")
        print("💡 Vérifiez vos identifiants GitHub et réessayez")
        return False

if __name__ == "__main__":
    try:
        success = main()
        if success:
            print("\n🎊 FÉLICITATIONS ! Votre projet est maintenant sur GitHub !")
        else:
            print("\n😞 Publication échouée. Consultez les messages d'erreur ci-dessus.")
        
        input("\nAppuyez sur Entrée pour fermer...")
        
    except KeyboardInterrupt:
        print("\n\n⏹️ Publication annulée par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue: {e}")
        input("\nAppuyez sur Entrée pour fermer...")