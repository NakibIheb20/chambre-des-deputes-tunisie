"""
Clean launcher for the Chambre des Députés application
Suppresses deprecation warnings for a cleaner experience
"""
import warnings
import sys
import os

# Suppress PyQt5 deprecation warnings
warnings.filterwarnings("ignore", category=DeprecationWarning, module=".*PyQt5.*")
warnings.filterwarnings("ignore", message=".*sipPyTypeDict.*")

def main():
    """Clean main launcher"""
    print("🏛️ Système de Gestion - Chambre des Députés")
    print("=" * 50)
    print("🚀 Lancement de l'application...")
    
    try:
        # Import and run the main application
        from src.main_application import main as run_app
        run_app()
        
    except ImportError as e:
        print(f"❌ Erreur d'importation: {e}")
        print("💡 Assurez-vous que PyQt5 est installé:")
        print("   pip install PyQt5==5.15.9")
        
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        print("🔧 Vérifiez la configuration dans config.py")
        
    finally:
        print("\n✅ Application fermée")

if __name__ == "__main__":
    main()