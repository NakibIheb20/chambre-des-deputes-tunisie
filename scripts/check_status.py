"""
Status checker for the improved application
"""
import sys
import os
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings("ignore")

def check_dependencies():
    """Check if all required dependencies are available"""
    print("🔍 Vérification des dépendances...")
    print("-" * 40)
    
    dependencies = [
        ("PyQt5", "PyQt5.QtWidgets"),
        ("PostgreSQL Adapter", "psycopg2"),
        ("Matplotlib", "matplotlib.pyplot"),
        ("Config", "config"),
        ("Database Manager", "database_manager"),
        ("Base Window", "base_window")
    ]
    
    success_count = 0
    for name, module in dependencies:
        try:
            __import__(module)
            print(f"✅ {name}: Disponible")
            success_count += 1
        except ImportError:
            print(f"❌ {name}: Manquant")
        except Exception as e:
            print(f"⚠️ {name}: Problème ({str(e)[:50]}...)")
    
    print(f"\n📊 Résultat: {success_count}/{len(dependencies)} dépendances OK")
    return success_count == len(dependencies)

def check_database_connection():
    """Check database connection"""
    print("\n🔗 Test de connexion à la base de données...")
    print("-" * 40)
    
    try:
        from database_manager import DatabaseManager
        db = DatabaseManager()
        
        if db.test_connection():
            print("✅ Connexion à la base de données: OK")
            return True
        else:
            print("❌ Connexion à la base de données: Échec")
            print("💡 Vérifiez que PostgreSQL est démarré")
            print("💡 Vérifiez les paramètres dans config.py")
            return False
            
    except Exception as e:
        print(f"❌ Erreur de connexion: {str(e)[:100]}...")
        print("💡 Vérifiez la configuration dans config.py")
        return False

def check_modules():
    """Check if improved modules can be imported"""
    print("\n🏗️ Vérification des modules améliorés...")
    print("-" * 40)
    
    modules = [
        ("Députés", "depute_improved"),
        ("Fonctionnaires", "fonctionnaire_improved"),
        ("Commissions", "commission_improved"),
        ("Activités", "activite_improved"),
        ("Application Principale", "main_application")
    ]
    
    success_count = 0
    for name, module in modules:
        try:
            __import__(module)
            print(f"✅ Module {name}: OK")
            success_count += 1
        except ImportError as e:
            print(f"❌ Module {name}: Erreur d'importation")
        except Exception as e:
            print(f"⚠️ Module {name}: Problème ({str(e)[:50]}...)")
    
    print(f"\n📊 Résultat: {success_count}/{len(modules)} modules OK")
    return success_count == len(modules)

def show_application_info():
    """Show application information"""
    print("\n📋 Informations sur l'application...")
    print("-" * 40)
    
    try:
        from config.config import Config
        print(f"📱 Nom: {Config.APP_TITLE}")
        print(f"🔢 Version: {Config.APP_VERSION}")
        print(f"🎨 Thème: Moderne avec couleurs cohérentes")
        print(f"🏗️ Architecture: Modulaire avec classes de base")
        print(f"⚡ Performance: Pool de connexions optimisé")
        
    except Exception as e:
        print(f"⚠️ Impossible de charger les informations: {e}")

def show_usage_tips():
    """Show usage tips"""
    print("\n💡 Conseils d'utilisation...")
    print("-" * 40)
    
    tips = [
        "🚀 Lancez avec: python launch_clean.py (sans warnings)",
        "🚀 Ou utilisez: run_application.bat (interface Windows)",
        "🔍 Utilisez la recherche dans chaque module",
        "📊 Explorez l'onglet Statistiques dans les modules",
        "🧭 Naviguez avec la sidebar à gauche",
        "⚙️ Modifiez config.py pour personnaliser",
        "🔄 Redémarrez après modification de config.py"
    ]
    
    for tip in tips:
        print(f"  {tip}")

def main():
    """Main status check function"""
    print("🏛️ VÉRIFICATION DU SYSTÈME - CHAMBRE DES DÉPUTÉS")
    print("=" * 60)
    
    # Check dependencies
    deps_ok = check_dependencies()
    
    # Check database
    db_ok = check_database_connection()
    
    # Check modules
    modules_ok = check_modules()
    
    # Show app info
    show_application_info()
    
    # Show usage tips
    show_usage_tips()
    
    # Final status
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ FINAL")
    print("=" * 60)
    
    if deps_ok and modules_ok:
        print("🎉 SYSTÈME PRÊT!")
        print("✅ Toutes les vérifications sont passées")
        
        if db_ok:
            print("✅ Base de données connectée")
            print("\n🚀 Pour lancer l'application:")
            print("   python launch_clean.py")
            print("   ou double-cliquez sur run_application.bat")
        else:
            print("⚠️ Base de données non connectée")
            print("\n🔧 Actions requises:")
            print("   1. Démarrer PostgreSQL")
            print("   2. Vérifier config.py")
            print("   3. Relancer cette vérification")
    else:
        print("❌ PROBLÈMES DÉTECTÉS")
        print("🔧 Résolvez les erreurs ci-dessus avant de continuer")
        
        if not deps_ok:
            print("\n💡 Pour installer les dépendances:")
            print("   pip install PyQt5==5.15.9 psycopg2-binary matplotlib")

if __name__ == "__main__":
    main()