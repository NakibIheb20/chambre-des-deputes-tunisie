# 🧪 Tests - Suite de Tests

Ce dossier contient les tests pour le projet Chambre des Députés.

## 📋 **Structure des Tests**

```
tests/
├── __init__.py
├── test_database.py         # Tests base de données
├── test_modules.py          # Tests modules métier
├── test_ui.py              # Tests interface utilisateur
├── test_integration.py     # Tests d'intégration
├── conftest.py             # Configuration pytest
└── fixtures/               # Données de test
    ├── sample_data.py
    └── test_database.db
```

## 🚀 **Lancement des Tests**

### **Installation des Dépendances de Test**
```bash
pip install pytest pytest-qt pytest-cov
```

### **Exécution des Tests**
```bash
# Tous les tests
pytest

# Tests avec couverture
pytest --cov=src

# Tests spécifiques
pytest tests/test_database.py
pytest tests/test_modules.py

# Tests avec sortie détaillée
pytest -v

# Tests en mode watch (développement)
pytest-watch
```

## 📊 **Types de Tests**

### **1. Tests Unitaires**
- Tests des fonctions individuelles
- Tests des classes métier
- Tests des utilitaires

### **2. Tests d'Intégration**
- Tests base de données
- Tests modules complets
- Tests workflow utilisateur

### **3. Tests Interface**
- Tests PyQt5 avec pytest-qt
- Tests interactions utilisateur
- Tests affichage des données

## 🎯 **Tests à Implémenter**

### **Base de Données** (`test_database.py`)
```python
def test_sqlite_connection():
    """Test connexion SQLite"""
    pass

def test_postgresql_connection():
    """Test connexion PostgreSQL"""
    pass

def test_depute_crud():
    """Test CRUD députés"""
    pass
```

### **Modules Métier** (`test_modules.py`)
```python
def test_depute_module_creation():
    """Test création module député"""
    pass

def test_search_functionality():
    """Test recherche en temps réel"""
    pass

def test_statistics_generation():
    """Test génération statistiques"""
    pass
```

### **Interface** (`test_ui.py`)
```python
def test_main_window_creation(qtbot):
    """Test création fenêtre principale"""
    pass

def test_navigation_sidebar(qtbot):
    """Test navigation sidebar"""
    pass

def test_module_loading(qtbot):
    """Test chargement modules"""
    pass
```

## 🔧 **Configuration**

### **conftest.py**
```python
import pytest
import sys
import os
from PyQt5.QtWidgets import QApplication

# Ajouter src au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

@pytest.fixture(scope="session")
def qapp():
    """Fixture QApplication pour tests PyQt5"""
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    yield app
    app.quit()

@pytest.fixture
def test_db():
    """Fixture base de données de test"""
    # Configuration base de test
    pass
```

## 📈 **Couverture de Code**

### **Objectifs**
- **Couverture globale** : > 80%
- **Modules critiques** : > 90%
- **Base de données** : > 95%

### **Rapport de Couverture**
```bash
# Générer rapport HTML
pytest --cov=src --cov-report=html

# Voir rapport
open htmlcov/index.html
```

## 🚀 **Intégration Continue**

Les tests sont automatiquement exécutés via GitHub Actions :

```yaml
# .github/workflows/ci.yml
- name: Run tests
  run: |
    pytest --cov=src --cov-report=xml
    
- name: Upload coverage
  uses: codecov/codecov-action@v3
```

## 📝 **Bonnes Pratiques**

### **Nommage**
- `test_` préfixe obligatoire
- Noms descriptifs et clairs
- Organisation par module

### **Structure**
- **Arrange** : Préparer les données
- **Act** : Exécuter l'action
- **Assert** : Vérifier le résultat

### **Fixtures**
- Réutiliser les configurations communes
- Isoler les tests
- Nettoyer après chaque test

## 🎯 **Roadmap Tests**

### **Phase 1 - Tests Basiques**
- [ ] Tests connexion base de données
- [ ] Tests CRUD basiques
- [ ] Tests imports modules

### **Phase 2 - Tests Avancés**
- [ ] Tests interface utilisateur
- [ ] Tests recherche temps réel
- [ ] Tests statistiques

### **Phase 3 - Tests Complets**
- [ ] Tests d'intégration complets
- [ ] Tests performance
- [ ] Tests sécurité

## 📞 **Support**

Pour ajouter des tests :
1. Créez le fichier de test approprié
2. Suivez les conventions de nommage
3. Ajoutez les fixtures nécessaires
4. Documentez les cas de test
5. Exécutez et validez

**Les tests sont essentiels pour maintenir la qualité du code !** 🧪