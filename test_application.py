"""
Test script for the improved application
"""
import sys
import os
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QTimer

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("Testing imports...")
        
        # Test core modules
        import config
        print("✓ Config module imported")
        
        import database_manager
        print("✓ Database manager imported")
        
        import base_window
        print("✓ Base window imported")
        
        import depute_improved
        print("✓ Deputy module imported")
        
        import fonctionnaire_improved
        print("✓ Civil servant module imported")
        
        import main_application
        print("✓ Main application imported")
        
        return True
        
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_database_connection():
    """Test database connection"""
    try:
        print("\nTesting database connection...")
        from database_manager import DatabaseManager
        
        db = DatabaseManager()
        if db.test_connection():
            print("✓ Database connection successful")
            return True
        else:
            print("✗ Database connection failed")
            return False
            
    except Exception as e:
        print(f"✗ Database connection error: {e}")
        return False

def test_gui_creation():
    """Test GUI creation"""
    try:
        print("\nTesting GUI creation...")
        
        app = QApplication(sys.argv)
        
        # Test deputy window
        from depute_improved import DeputeWindow
        deputy_window = DeputeWindow()
        print("✓ Deputy window created")
        
        # Test civil servant window
        from fonctionnaire_improved import FonctionnaireWindow
        cs_window = FonctionnaireWindow()
        print("✓ Civil servant window created")
        
        # Test main application
        from main_application import MainApplication
        main_app = MainApplication()
        print("✓ Main application created")
        
        # Clean up
        deputy_window.close()
        cs_window.close()
        main_app.close()
        app.quit()
        
        return True
        
    except Exception as e:
        print(f"✗ GUI creation error: {e}")
        return False

def run_tests():
    """Run all tests"""
    print("=" * 50)
    print("TESTING IMPROVED APPLICATION")
    print("=" * 50)
    
    tests = [
        ("Import Tests", test_imports),
        ("Database Connection", test_database_connection),
        ("GUI Creation", test_gui_creation),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        print("-" * 30)
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    for test_name, result in results:
        status = "PASSED" if result else "FAILED"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nTotal: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("\n🎉 All tests passed! The application is ready to use.")
        print("\nTo run the application:")
        print("python main_application.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        print("\nCommon solutions:")
        print("1. Install missing dependencies: pip install -r requirements.txt")
        print("2. Check database configuration in config.py")
        print("3. Ensure PostgreSQL is running")

if __name__ == "__main__":
    run_tests()