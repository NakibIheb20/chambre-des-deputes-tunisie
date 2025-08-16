"""
Docker setup script for PostgreSQL
"""
import subprocess
import sys
import time
import os
import json

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"🐳 {title}")
    print("=" * 60)

def print_step(step_num, description):
    """Print formatted step"""
    print(f"\n{step_num}️⃣ {description}")
    print("-" * 40)

def check_docker():
    """Check if Docker is installed and running"""
    print_step(1, "VÉRIFICATION DE DOCKER")
    
    try:
        # Check if Docker is installed
        result = subprocess.run(['docker', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✅ Docker installé: {result.stdout.strip()}")
        else:
            print("❌ Docker non trouvé")
            return False
        
        # Check if Docker is running
        result = subprocess.run(['docker', 'info'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Docker est en cours d'exécution")
            return True
        else:
            print("❌ Docker n'est pas en cours d'exécution")
            print("💡 Démarrez Docker Desktop")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Timeout lors de la vérification Docker")
        return False
    except FileNotFoundError:
        print("❌ Docker n'est pas installé")
        print("💡 Installez Docker Desktop depuis https://docker.com")
        return False
    except Exception as e:
        print(f"❌ Erreur lors de la vérification Docker: {e}")
        return False

def check_docker_compose():
    """Check if Docker Compose is available"""
    try:
        result = subprocess.run(['docker', 'compose', 'version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✅ Docker Compose disponible: {result.stdout.strip()}")
            return True
        else:
            # Try old docker-compose command
            result = subprocess.run(['docker-compose', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print(f"✅ Docker Compose (legacy) disponible: {result.stdout.strip()}")
                return True
            else:
                print("❌ Docker Compose non disponible")
                return False
    except Exception as e:
        print(f"❌ Erreur lors de la vérification Docker Compose: {e}")
        return False

def start_postgresql_container():
    """Start PostgreSQL container using Docker Compose"""
    print_step(2, "DÉMARRAGE DU CONTAINER POSTGRESQL")
    
    try:
        # Check if docker-compose.yml exists
        if not os.path.exists('docker-compose.yml'):
            print("❌ Fichier docker-compose.yml non trouvé")
            return False
        
        print("🚀 Démarrage des containers...")
        
        # Try docker compose (new command)
        try:
            result = subprocess.run(['docker', 'compose', 'up', '-d'], 
                                  capture_output=True, text=True, timeout=120)
        except:
            # Fallback to docker-compose (legacy)
            result = subprocess.run(['docker-compose', 'up', '-d'], 
                                  capture_output=True, text=True, timeout=120)
        
        if result.returncode == 0:
            print("✅ Containers démarrés avec succès")
            print("\n📋 Containers actifs:")
            
            # Show running containers
            result = subprocess.run(['docker', 'ps', '--format', 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print(result.stdout)
            
            return True
        else:
            print(f"❌ Erreur lors du démarrage: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Timeout lors du démarrage des containers")
        return False
    except Exception as e:
        print(f"❌ Erreur lors du démarrage: {e}")
        return False

def wait_for_postgresql():
    """Wait for PostgreSQL to be ready"""
    print_step(3, "ATTENTE DE POSTGRESQL")
    
    max_attempts = 30
    attempt = 0
    
    while attempt < max_attempts:
        try:
            # Try to connect to PostgreSQL
            result = subprocess.run([
                'docker', 'exec', 'chambre_deputes_db', 
                'pg_isready', '-U', 'admin_chambre', '-d', 'chambre_des_deputes'
            ], capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                print("✅ PostgreSQL est prêt!")
                return True
            else:
                attempt += 1
                print(f"⏳ Tentative {attempt}/{max_attempts} - PostgreSQL pas encore prêt...")
                time.sleep(2)
                
        except Exception as e:
            attempt += 1
            print(f"⏳ Tentative {attempt}/{max_attempts} - Erreur: {e}")
            time.sleep(2)
    
    print("❌ PostgreSQL n'est pas prêt après 60 secondes")
    return False

def show_connection_info():
    """Show database connection information"""
    print_step(4, "INFORMATIONS DE CONNEXION")
    
    print("📋 Informations de connexion PostgreSQL:")
    print("   Host: localhost")
    print("   Port: 5432")
    print("   Database: chambre_des_deputes")
    print("   User: admin_chambre")
    print("   Password: chambre_secure_2024")
    
    print("\n🌐 pgAdmin (Interface Web):")
    print("   URL: http://localhost:8080")
    print("   Email: admin@chambre.gov")
    print("   Password: admin123")
    
    print("\n⚙️ Configuration dans l'application:")
    print("   Le fichier config.py est déjà configuré pour Docker")
    print("   DATABASE_TYPE = 'postgresql' (par défaut)")

def test_application_connection():
    """Test application connection to database"""
    print_step(5, "TEST DE CONNEXION APPLICATION")
    
    try:
        # Set environment variable for PostgreSQL
        os.environ['DB_TYPE'] = 'postgresql'
        
        # Import and test database manager
        from database_manager_multi import DatabaseManager
        
        db = DatabaseManager()
        if db.test_connection():
            print("✅ Connexion application ↔ PostgreSQL réussie!")
            
            # Test some queries
            deputes = db.execute_query("SELECT COUNT(*) as count FROM deputes")
            print(f"📊 Députés dans la base: {deputes[0]['count']}")
            
            commissions = db.execute_query("SELECT COUNT(*) as count FROM commissions")
            print(f"📊 Commissions dans la base: {commissions[0]['count']}")
            
            return True
        else:
            print("❌ Échec de la connexion application ↔ PostgreSQL")
            return False
            
    except Exception as e:
        print(f"❌ Erreur lors du test de connexion: {e}")
        return False

def show_management_commands():
    """Show Docker management commands"""
    print_step(6, "COMMANDES DE GESTION DOCKER")
    
    commands = [
        ("Voir les containers", "docker ps"),
        ("Arrêter les containers", "docker compose down"),
        ("Redémarrer les containers", "docker compose restart"),
        ("Voir les logs PostgreSQL", "docker logs chambre_deputes_db"),
        ("Voir les logs pgAdmin", "docker logs chambre_pgadmin"),
        ("Accéder au container PostgreSQL", "docker exec -it chambre_deputes_db bash"),
        ("Sauvegarder la base", "docker exec chambre_deputes_db pg_dump -U admin_chambre chambre_des_deputes > backup.sql"),
        ("Supprimer tout (ATTENTION!)", "docker compose down -v")
    ]
    
    for description, command in commands:
        print(f"   {description}:")
        print(f"   {command}")
        print()

def main():
    """Main setup function"""
    print_header("CONFIGURATION POSTGRESQL AVEC DOCKER")
    
    print("🎯 Ce script va configurer PostgreSQL avec Docker pour votre application")
    print("   Chambre des Députés.")
    
    # Step 1: Check Docker
    if not check_docker():
        print("\n❌ Docker n'est pas disponible. Installation requise.")
        return False
    
    if not check_docker_compose():
        print("\n❌ Docker Compose n'est pas disponible.")
        return False
    
    # Step 2: Start containers
    if not start_postgresql_container():
        print("\n❌ Impossible de démarrer les containers.")
        return False
    
    # Step 3: Wait for PostgreSQL
    if not wait_for_postgresql():
        print("\n❌ PostgreSQL n'est pas prêt.")
        return False
    
    # Step 4: Show connection info
    show_connection_info()
    
    # Step 5: Test application connection
    connection_ok = test_application_connection()
    
    # Step 6: Show management commands
    show_management_commands()
    
    # Final message
    print_header("CONFIGURATION TERMINÉE")
    
    if connection_ok:
        print("🎉 SUCCÈS! PostgreSQL avec Docker est configuré et fonctionnel.")
        print("\n🚀 Pour lancer votre application:")
        print("   python launch_clean.py")
        print("\n🌐 Pour accéder à pgAdmin:")
        print("   http://localhost:8080")
    else:
        print("⚠️ Configuration Docker OK, mais problème de connexion application.")
        print("🔧 Vérifiez les logs et relancez le test.")
    
    return connection_ok

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ Configuration interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue: {e}")
        print("🔧 Contactez le support technique")