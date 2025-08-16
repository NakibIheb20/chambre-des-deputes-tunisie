"""
Setup script for the improved Chambre des Députés project
"""
import subprocess
import sys
import os
from pathlib import Path

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"🔧 {title}")
    print("=" * 60)

def print_step(step_num, description):
    """Print a formatted step"""
    print(f"\n{step_num}️⃣ {description}")
    print("-" * 40)

def install_dependencies():
    """Install required Python packages"""
    print_step(1, "INSTALLATION DES DÉPENDANCES")
    
    packages = [
        "PyQt5==5.15.9",
        "psycopg2-binary==2.9.7", 
        "matplotlib==3.7.2"
    ]
    
    for package in packages:
        print(f"📦 Installation de {package}...")
        try:
            result = subprocess.run([
                sys.executable, "-m", "pip", "install", package
            ], capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                print(f"✅ {package} installé avec succès")
            else:
                print(f"⚠️ Problème avec {package}: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            print(f"⏰ Timeout lors de l'installation de {package}")
        except Exception as e:
            print(f"❌ Erreur lors de l'installation de {package}: {e}")

def check_database_config():
    """Check and help configure database settings"""
    print_step(2, "CONFIGURATION DE LA BASE DE DONNÉES")
    
    config_file = Path("config.py")
    if config_file.exists():
        print("✅ Fichier config.py trouvé")
        print("\n📝 Configuration actuelle dans config.py:")
        print("   - Database: Chambre_des_deputes")
        print("   - Host: localhost")
        print("   - User: postgres")
        print("   - Password: finix1000")
        print("   - Port: 5432")
        
        print("\n💡 Pour modifier la configuration:")
        print("   1. Éditez le fichier config.py")
        print("   2. Ou utilisez des variables d'environnement:")
        print("      set DB_HOST=votre_host")
        print("      set DB_USER=votre_utilisateur")
        print("      set DB_PASSWORD=votre_mot_de_passe")
        print("      set DB_NAME=votre_base_de_donnees")
        print("      set DB_PORT=votre_port")
    else:
        print("❌ Fichier config.py non trouvé")

def create_desktop_shortcut():
    """Create a desktop shortcut (Windows)"""
    print_step(3, "CRÉATION DU RACCOURCI BUREAU")
    
    try:
        import winshell
        from win32com.client import Dispatch
        
        desktop = winshell.desktop()
        path = os.path.join(desktop, "Chambre des Députés.lnk")
        target = os.path.join(os.getcwd(), "main_application.py")
        wDir = os.getcwd()
        icon = target
        
        shell = Dispatch('WScript.Shell')
        shortcut = shell.CreateShortCut(path)
        shortcut.Targetpath = sys.executable
        shortcut.Arguments = f'"{target}"'
        shortcut.WorkingDirectory = wDir
        shortcut.IconLocation = icon
        shortcut.save()
        
        print("✅ Raccourci créé sur le bureau")
        
    except ImportError:
        print("⚠️ Modules winshell/pywin32 non disponibles")
        print("💡 Vous pouvez créer manuellement un raccourci vers:")
        print(f"   python \"{os.path.join(os.getcwd(), 'main_application.py')}\"")
    except Exception as e:
        print(f"⚠️ Impossible de créer le raccourci: {e}")

def test_installation():
    """Test the installation"""
    print_step(4, "TEST DE L'INSTALLATION")
    
    # Test imports
    test_modules = [
        ("PyQt5.QtWidgets", "PyQt5"),
        ("psycopg2", "PostgreSQL adapter"),
        ("matplotlib", "Matplotlib"),
        ("config", "Configuration"),
        ("database_manager", "Database Manager"),
        ("base_window", "Base Window"),
    ]
    
    success_count = 0
    for module, description in test_modules:
        try:
            __import__(module)
            print(f"✅ {description}: OK")
            success_count += 1
        except ImportError as e:
            print(f"❌ {description}: {e}")
        except Exception as e:
            print(f"⚠️ {description}: {e}")
    
    print(f"\n📊 Résultat: {success_count}/{len(test_modules)} modules OK")
    
    if success_count == len(test_modules):
        print("🎉 Installation complète et fonctionnelle!")
        return True
    else:
        print("⚠️ Installation incomplète - vérifiez les erreurs ci-dessus")
        return False

def show_usage_guide():
    """Show usage guide"""
    print_step(5, "GUIDE D'UTILISATION")
    
    print("🚀 LANCEMENT DE L'APPLICATION:")
    print("   python main_application.py")
    
    print("\n🧪 TEST DE L'APPLICATION:")
    print("   python test_application.py")
    
    print("\n📊 ANALYSE DU PROJET:")
    print("   python simple_test.py")
    
    print("\n🏗️ MODULES DISPONIBLES:")
    modules = [
        "🏠 Tableau de bord - Statistiques générales",
        "👥 Députés - Gestion avec graphiques par bloc", 
        "👔 Fonctionnaires - Gestion par service",
        "🏛️ Commissions - Gestion avec présidents",
        "📅 Activités - Planification et suivi"
    ]
    
    for module in modules:
        print(f"   {module}")
    
    print("\n💡 CONSEILS:")
    print("   - Assurez-vous que PostgreSQL est démarré")
    print("   - Vérifiez la configuration de la base de données")
    print("   - Utilisez la recherche dans chaque module")
    print("   - Explorez les onglets Gestion et Statistiques")

def create_batch_file():
    """Create a batch file for easy launching"""
    print_step(6, "CRÉATION DU FICHIER DE LANCEMENT")
    
    batch_content = f"""@echo off
title Chambre des Députés - Système de Gestion
echo.
echo ================================================
echo    SYSTÈME DE GESTION - CHAMBRE DES DÉPUTÉS
echo ================================================
echo.
echo Lancement de l'application...
echo.

cd /d "{os.getcwd()}"
"{sys.executable}" main_application.py

if errorlevel 1 (
    echo.
    echo ❌ Erreur lors du lancement
    echo Vérifiez que les dépendances sont installées
    echo.
    pause
) else (
    echo.
    echo ✅ Application fermée normalement
)
"""
    
    try:
        with open("lancer_application.bat", "w", encoding="utf-8") as f:
            f.write(batch_content)
        print("✅ Fichier lancer_application.bat créé")
        print("💡 Double-cliquez sur ce fichier pour lancer l'application")
    except Exception as e:
        print(f"⚠️ Impossible de créer le fichier batch: {e}")

def main():
    """Main setup function"""
    print_header("CONFIGURATION DU PROJET CHAMBRE DES DÉPUTÉS")
    
    print("🎯 Ce script va configurer votre environnement pour utiliser")
    print("   la version améliorée du système de gestion.")
    
    # Check if we're in the right directory
    if not os.path.exists("main_application.py"):
        print("\n❌ ERREUR: Fichier main_application.py non trouvé")
        print("💡 Assurez-vous d'être dans le bon répertoire")
        return
    
    try:
        # Step 1: Install dependencies
        install_dependencies()
        
        # Step 2: Check database config
        check_database_config()
        
        # Step 3: Create shortcuts
        create_desktop_shortcut()
        
        # Step 4: Test installation
        installation_ok = test_installation()
        
        # Step 5: Show usage guide
        show_usage_guide()
        
        # Step 6: Create batch file
        create_batch_file()
        
        # Final message
        print_header("CONFIGURATION TERMINÉE")
        
        if installation_ok:
            print("🎉 SUCCÈS! Votre projet est prêt à être utilisé.")
            print("\n🚀 Pour commencer:")
            print("   1. Double-cliquez sur 'lancer_application.bat'")
            print("   2. Ou exécutez: python main_application.py")
            print("\n📚 Documentation complète disponible dans README.md")
        else:
            print("⚠️ Configuration incomplète.")
            print("🔧 Vérifiez les erreurs ci-dessus et relancez le script.")
            
    except KeyboardInterrupt:
        print("\n\n⏹️ Configuration interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue: {e}")
        print("🔧 Contactez le support technique")

if __name__ == "__main__":
    main()