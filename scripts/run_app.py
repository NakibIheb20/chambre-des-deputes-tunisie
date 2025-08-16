"""
Lanceur interactif pour l'application Chambre des Députés
L'application reste ouverte jusqu'à fermeture manuelle
"""
import warnings
import sys
import os

# Ajouter le répertoire racine au path Python
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
sys.path.insert(0, project_root)

# Suppress PyQt5 deprecation warnings
warnings.filterwarnings("ignore", category=DeprecationWarning, module=".*PyQt5.*")
warnings.filterwarnings("ignore", message=".*sipPyTypeDict.*")

def main():
    """Lanceur interactif principal"""
    print("🏛️ Système de Gestion - Chambre des Députés")
    print("=" * 50)
    print("🚀 Lancement de l'application...")
    print()
    
    try:
        # Import required modules
        from PyQt5.QtWidgets import QApplication
        from src.main_application import MainApplication
        from src.database.database_manager import DatabaseManager
        
        # Test database connection first
        print("🔍 Test de connexion à la base de données...")
        db_manager = DatabaseManager()
        if not db_manager.test_connection():
            print("❌ Impossible de se connecter à la base de données")
            print("💡 Vérifiez votre configuration dans config.py")
            input("\nAppuyez sur Entrée pour fermer...")
            return
        
        print(f"✅ Connecté à la base de données: {db_manager.db_type.upper()}")
        
        # Show database info
        if db_manager.db_type == 'postgresql':
            print("🐳 PostgreSQL Docker - Base professionnelle")
        else:
            print("📁 SQLite - Base de développement")
        
        print()
        print("🎯 Ouverture de l'interface utilisateur...")
        print("💡 L'application va s'ouvrir dans une nouvelle fenêtre")
        print("🖱️ Fermez la fenêtre pour quitter l'application")
        print()
        
        # Create and run application
        app = QApplication(sys.argv)
        
        # Set application properties
        app.setApplicationName("Chambre des Députés")
        app.setApplicationVersion("2.0")
        app.setOrganizationName("République de Guinée")
        
        # Create main window
        main_window = MainApplication()
        main_window.show()
        
        print("🖥️ Interface ouverte - Utilisez l'application normalement")
        print("=" * 50)
        print()
        
        # Start event loop - L'application reste ouverte
        exit_code = app.exec_()
        
        print("\n" + "=" * 50)
        print("✅ Application fermée normalement")
        print("👋 Merci d'avoir utilisé le système de gestion")
        
        return exit_code
        
    except ImportError as e:
        print(f"❌ Erreur d'importation: {e}")
        print("💡 Assurez-vous que PyQt5 est installé:")
        print("   pip install PyQt5==5.15.9")
        input("\nAppuyez sur Entrée pour fermer...")
        
    except KeyboardInterrupt:
        print("\n⏹️ Application interrompue par l'utilisateur")
        print("✅ Fermeture propre")
        
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        print("🔧 Vérifiez la configuration dans config.py")
        print("📋 Détails de l'erreur:")
        import traceback
        traceback.print_exc()
        input("\nAppuyez sur Entrée pour fermer...")

if __name__ == "__main__":
    main()