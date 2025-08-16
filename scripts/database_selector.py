"""
Database selector script - Choose between PostgreSQL and SQLite
"""
import os
import sys
import subprocess

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"🗄️ {title}")
    print("=" * 60)

def show_database_options():
    """Show available database options"""
    print("Choisissez votre base de données:")
    print()
    print("1️⃣ PostgreSQL avec Docker (Recommandé)")
    print("   ✅ Base de données professionnelle")
    print("   ✅ Haute performance")
    print("   ✅ Fonctionnalités avancées")
    print("   ✅ Interface pgAdmin incluse")
    print("   ⚠️ Nécessite Docker")
    print()
    print("2️⃣ SQLite (Simple et rapide)")
    print("   ✅ Aucune installation requise")
    print("   ✅ Fichier local simple")
    print("   ✅ Parfait pour développement/test")
    print("   ✅ Démarrage immédiat")
    print("   ⚠️ Moins de fonctionnalités avancées")
    print()
    print("3️⃣ Voir la configuration actuelle")
    print()
    print("0️⃣ Quitter")

def get_current_config():
    """Get current database configuration"""
    try:
        # Check environment variable
        db_type = os.getenv('DB_TYPE', 'postgresql')
        
        # Check config file
        try:
            from config.config import Config
            config_db_type = Config.DATABASE_TYPE
            config_db_config = Config.DATABASE_CONFIG
            
            print(f"📋 Configuration actuelle:")
            print(f"   Type: {config_db_type}")
            
            if config_db_type == 'postgresql':
                print(f"   Host: {config_db_config.get('host', 'N/A')}")
                print(f"   Port: {config_db_config.get('port', 'N/A')}")
                print(f"   Database: {config_db_config.get('database', 'N/A')}")
                print(f"   User: {config_db_config.get('user', 'N/A')}")
            else:
                print(f"   Fichier: {config_db_config.get('database', 'N/A')}")
            
        except Exception as e:
            print(f"⚠️ Erreur lecture config.py: {e}")
            
    except Exception as e:
        print(f"❌ Erreur lors de la lecture de la configuration: {e}")

def setup_postgresql():
    """Setup PostgreSQL with Docker"""
    print_header("CONFIGURATION POSTGRESQL")
    
    print("🐳 Configuration de PostgreSQL avec Docker...")
    print()
    
    # Set environment variable
    os.environ['DB_TYPE'] = 'postgresql'
    
    # Check if Docker setup script exists
    if os.path.exists('docker_setup.py'):
        print("🚀 Lancement du script de configuration Docker...")
        try:
            result = subprocess.run([sys.executable, 'docker_setup.py'], 
                                  capture_output=False, text=True)
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Erreur lors de l'exécution du script Docker: {e}")
            return False
    else:
        print("❌ Script docker_setup.py non trouvé")
        print("💡 Assurez-vous que tous les fichiers sont présents")
        return False

def setup_sqlite():
    """Setup SQLite database"""
    print_header("CONFIGURATION SQLITE")
    
    print("📁 Configuration de SQLite...")
    print()
    
    # Set environment variable
    os.environ['DB_TYPE'] = 'sqlite'
    
    try:
        # Test SQLite setup
        from src.database.database_manager import DatabaseManager
        
        print("🔧 Initialisation de la base SQLite...")
        db = DatabaseManager()
        
        if db.test_connection():
            print("✅ Base de données SQLite créée et initialisée!")
            
            # Show database info
            db_path = db.config['database']
            if os.path.exists(db_path):
                size = os.path.getsize(db_path)
                print(f"📊 Fichier: {db_path}")
                print(f"📊 Taille: {size} bytes")
            
            # Test some queries
            try:
                deputes = db.execute_query("SELECT COUNT(*) as count FROM deputes")
                print(f"📊 Députés: {deputes[0]['count']}")
                
                commissions = db.execute_query("SELECT COUNT(*) as count FROM commissions")
                print(f"📊 Commissions: {commissions[0]['count']}")
                
                fonctionnaires = db.execute_query("SELECT COUNT(*) as count FROM fonctionnaires")
                print(f"📊 Fonctionnaires: {fonctionnaires[0]['count']}")
                
            except Exception as e:
                print(f"⚠️ Erreur lors du test des données: {e}")
            
            return True
        else:
            print("❌ Échec de l'initialisation SQLite")
            return False
            
    except Exception as e:
        print(f"❌ Erreur lors de la configuration SQLite: {e}")
        return False

def test_current_setup():
    """Test current database setup"""
    print_header("TEST DE LA CONFIGURATION ACTUELLE")
    
    try:
        from src.database.database_manager import DatabaseManager
        
        db = DatabaseManager()
        print(f"🗄️ Type de base de données: {db.db_type.upper()}")
        
        if db.test_connection():
            print("✅ Connexion à la base de données réussie!")
            
            # Test queries
            try:
                tables = ['deputes', 'fonctionnaires', 'commissions', 'activites']
                for table in tables:
                    try:
                        result = db.execute_query(f"SELECT COUNT(*) as count FROM {table}")
                        count = result[0]['count'] if result else 0
                        print(f"📊 {table.capitalize()}: {count} enregistrements")
                    except:
                        print(f"⚠️ {table.capitalize()}: Table non accessible")
                
                return True
            except Exception as e:
                print(f"⚠️ Erreur lors du test des tables: {e}")
                return True  # Connection OK même si tables ont des problèmes
        else:
            print("❌ Échec de la connexion à la base de données")
            return False
            
    except Exception as e:
        print(f"❌ Erreur lors du test: {e}")
        return False

def update_config_file(db_type):
    """Update config.py with selected database type"""
    try:
        config_path = 'config.py'
        if not os.path.exists(config_path):
            print("❌ Fichier config.py non trouvé")
            return False
        
        # Read current config
        with open(config_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Update DATABASE_TYPE
        if "DATABASE_TYPE = os.getenv('DB_TYPE', 'postgresql')" in content:
            content = content.replace(
                "DATABASE_TYPE = os.getenv('DB_TYPE', 'postgresql')",
                f"DATABASE_TYPE = os.getenv('DB_TYPE', '{db_type}')"
            )
        elif "DATABASE_TYPE = os.getenv('DB_TYPE', 'sqlite')" in content:
            content = content.replace(
                "DATABASE_TYPE = os.getenv('DB_TYPE', 'sqlite')",
                f"DATABASE_TYPE = os.getenv('DB_TYPE', '{db_type}')"
            )
        
        # Write updated config
        with open(config_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ Configuration mise à jour: {db_type}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la mise à jour de config.py: {e}")
        return False

def main():
    """Main database selector function"""
    print_header("SÉLECTEUR DE BASE DE DONNÉES")
    print("🎯 Configurez votre base de données pour l'application Chambre des Députés")
    
    while True:
        show_database_options()
        
        try:
            choice = input("\n👉 Votre choix (0-3): ").strip()
            
            if choice == '0':
                print("\n👋 Au revoir!")
                break
                
            elif choice == '1':
                # PostgreSQL with Docker
                success = setup_postgresql()
                if success:
                    update_config_file('postgresql')
                    print("\n🎉 PostgreSQL configuré avec succès!")
                    print("🚀 Vous pouvez maintenant lancer: python launch_clean.py")
                else:
                    print("\n❌ Échec de la configuration PostgreSQL")
                
                input("\nAppuyez sur Entrée pour continuer...")
                
            elif choice == '2':
                # SQLite
                success = setup_sqlite()
                if success:
                    update_config_file('sqlite')
                    print("\n🎉 SQLite configuré avec succès!")
                    print("🚀 Vous pouvez maintenant lancer: python launch_clean.py")
                else:
                    print("\n❌ Échec de la configuration SQLite")
                
                input("\nAppuyez sur Entrée pour continuer...")
                
            elif choice == '3':
                # Show current config
                get_current_config()
                print("\n🧪 Test de la configuration actuelle:")
                test_current_setup()
                
                input("\nAppuyez sur Entrée pour continuer...")
                
            else:
                print("❌ Choix invalide. Veuillez choisir entre 0 et 3.")
                
        except KeyboardInterrupt:
            print("\n\n⏹️ Sélection interrompue par l'utilisateur")
            break
        except Exception as e:
            print(f"\n❌ Erreur inattendue: {e}")

if __name__ == "__main__":
    main()