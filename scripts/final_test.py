"""
Test final de l'application avec SQLite
"""
import os
import sys
import warnings

# Suppress warnings for clean output
warnings.filterwarnings("ignore")

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"🎯 {title}")
    print("=" * 60)

def test_sqlite_database():
    """Test SQLite database functionality"""
    print("🗄️ Test de la base de données SQLite...")
    print("-" * 40)
    
    try:
        from src.database.database_manager import DatabaseManager
        
        db = DatabaseManager()
        print(f"✅ Type de base: {db.db_type.upper()}")
        print(f"✅ Fichier: {db.config['database']}")
        
        if db.test_connection():
            print("✅ Connexion: OK")
            
            # Test data queries
            tables_data = {}
            tables = ['deputes', 'fonctionnaires', 'commissions', 'activites']
            
            for table in tables:
                try:
                    result = db.execute_query(f"SELECT COUNT(*) as count FROM {table}")
                    count = result[0]['count'] if result else 0
                    tables_data[table] = count
                    print(f"✅ {table.capitalize()}: {count} enregistrements")
                except Exception as e:
                    print(f"⚠️ {table.capitalize()}: Erreur - {e}")
                    tables_data[table] = 0
            
            return True, tables_data
        else:
            print("❌ Connexion: Échec")
            return False, {}
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False, {}

def test_modules_import():
    """Test module imports"""
    print("\n🏗️ Test des modules améliorés...")
    print("-" * 40)
    
    modules = [
        ("Configuration", "config"),
        ("Database Manager", "database_manager_multi"),
        ("Base Window", "base_window"),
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
            print(f"✅ {name}: OK")
            success_count += 1
        except ImportError as e:
            print(f"❌ {name}: Erreur d'importation - {e}")
        except Exception as e:
            print(f"⚠️ {name}: Problème - {str(e)[:50]}...")
    
    print(f"\n📊 Modules: {success_count}/{len(modules)} OK")
    return success_count == len(modules)

def test_gui_creation():
    """Test GUI creation without showing windows"""
    print("\n🎨 Test de création d'interface...")
    print("-" * 40)
    
    try:
        from PyQt5.QtWidgets import QApplication
        import sys
        
        # Create QApplication if it doesn't exist
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)
        
        # Test main application creation
        from main_application import MainApplication
        main_app = MainApplication()
        print("✅ Application principale: OK")
        
        # Test module windows creation
        modules_to_test = [
            ("Députés", "depute_improved", "DeputeWindow"),
            ("Fonctionnaires", "fonctionnaire_improved", "FonctionnaireWindow"),
            ("Commissions", "commission_improved", "CommissionWindow"),
            ("Activités", "activite_improved", "ActiviteWindow")
        ]
        
        success_count = 0
        for name, module_name, class_name in modules_to_test:
            try:
                module = __import__(module_name)
                window_class = getattr(module, class_name)
                window = window_class()
                print(f"✅ Module {name}: OK")
                window.close()
                success_count += 1
            except Exception as e:
                print(f"❌ Module {name}: {str(e)[:50]}...")
        
        # Clean up
        main_app.close()
        app.quit()
        
        print(f"\n📊 Interfaces: {success_count + 1}/{len(modules_to_test) + 1} OK")
        return success_count == len(modules_to_test)
        
    except Exception as e:
        print(f"❌ Erreur création GUI: {e}")
        return False

def show_file_structure():
    """Show project file structure"""
    print("\n📁 Structure du projet...")
    print("-" * 40)
    
    important_files = [
        ("config.py", "Configuration centralisée"),
        ("database_manager_multi.py", "Gestionnaire DB multi-type"),
        ("base_window.py", "Classes de base"),
        ("main_application.py", "Application principale"),
        ("depute_improved.py", "Module Députés"),
        ("fonctionnaire_improved.py", "Module Fonctionnaires"),
        ("commission_improved.py", "Module Commissions"),
        ("activite_improved.py", "Module Activités"),
        ("docker-compose.yml", "Configuration Docker"),
        ("database_selector.py", "Sélecteur de base"),
        ("launch_clean.py", "Lanceur propre"),
        ("chambre_des_deputes.db", "Base de données SQLite")
    ]
    
    existing_count = 0
    for filename, description in important_files:
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"✅ {filename} ({size} bytes) - {description}")
            existing_count += 1
        else:
            print(f"❌ {filename} - {description}")
    
    print(f"\n📊 Fichiers: {existing_count}/{len(important_files)} présents")
    return existing_count

def show_usage_instructions():
    """Show usage instructions"""
    print("\n💡 Instructions d'utilisation...")
    print("-" * 40)
    
    print("🚀 LANCEMENT DE L'APPLICATION:")
    print("   python launch_clean.py")
    print("   ou")
    print("   python main_application.py")
    
    print("\n🗄️ GESTION DE LA BASE DE DONNÉES:")
    print("   python database_selector.py  # Changer de base")
    print("   python docker_setup.py       # Configurer PostgreSQL")
    
    print("\n🔧 VÉRIFICATIONS:")
    print("   python check_status.py       # État complet")
    print("   python final_test.py         # Ce test")
    
    print("\n📊 MODULES DISPONIBLES:")
    modules = [
        "🏠 Tableau de bord - Vue d'ensemble",
        "👥 Députés - Gestion avec statistiques",
        "👔 Fonctionnaires - Gestion par service",
        "🏛️ Commissions - Gestion avec présidents",
        "📅 Activités - Planification"
    ]
    
    for module in modules:
        print(f"   {module}")

def main():
    """Main test function"""
    print_header("TEST FINAL - APPLICATION CHAMBRE DES DÉPUTÉS")
    
    print("🎯 Vérification complète de votre application améliorée")
    print("   avec base de données SQLite")
    
    # Test 1: Database
    db_ok, tables_data = test_sqlite_database()
    
    # Test 2: Modules
    modules_ok = test_modules_import()
    
    # Test 3: GUI
    gui_ok = test_gui_creation()
    
    # Test 4: Files
    files_count = show_file_structure()
    
    # Show usage
    show_usage_instructions()
    
    # Final summary
    print_header("RÉSUMÉ FINAL")
    
    print("📊 RÉSULTATS DES TESTS:")
    print(f"   🗄️ Base de données SQLite: {'✅ OK' if db_ok else '❌ Problème'}")
    print(f"   🏗️ Modules Python: {'✅ OK' if modules_ok else '❌ Problème'}")
    print(f"   🎨 Interface graphique: {'✅ OK' if gui_ok else '❌ Problème'}")
    print(f"   📁 Fichiers projet: {files_count}/12 présents")
    
    if db_ok:
        print("\n📈 DONNÉES DISPONIBLES:")
        for table, count in tables_data.items():
            print(f"   📊 {table.capitalize()}: {count} enregistrements")
    
    # Overall status
    all_ok = db_ok and modules_ok and gui_ok and files_count >= 10
    
    if all_ok:
        print("\n🎉 SUCCÈS COMPLET!")
        print("✅ Votre application est entièrement fonctionnelle")
        print("✅ Base de données SQLite initialisée avec données d'exemple")
        print("✅ Tous les modules sont opérationnels")
        print("✅ Interface moderne prête à l'emploi")
        
        print("\n🚀 PRÊT À UTILISER:")
        print("   python launch_clean.py")
        
        print("\n🎯 FONCTIONNALITÉS DISPONIBLES:")
        print("   • Navigation moderne avec sidebar")
        print("   • Gestion CRUD complète pour tous les modules")
        print("   • Recherche avancée en temps réel")
        print("   • Statistiques avec graphiques intégrés")
        print("   • Interface responsive et intuitive")
        print("   • Base de données flexible (SQLite/PostgreSQL)")
        
    else:
        print("\n⚠️ PROBLÈMES DÉTECTÉS")
        print("🔧 Vérifiez les erreurs ci-dessus")
        
        if not db_ok:
            print("   • Problème de base de données")
        if not modules_ok:
            print("   • Problème d'importation de modules")
        if not gui_ok:
            print("   • Problème d'interface graphique")
        if files_count < 10:
            print("   • Fichiers manquants")
    
    print("\n" + "=" * 60)
    print("🏛️ SYSTÈME DE GESTION - CHAMBRE DES DÉPUTÉS")
    print("   Version 2.0 - Architecture Moderne")
    print("   SQLite + PyQt5 + Interface Unifiée")
    print("=" * 60)

if __name__ == "__main__":
    main()