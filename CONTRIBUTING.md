# 🤝 Guide de Contribution

Merci de votre intérêt pour contribuer au projet **Système de Gestion - Chambre des Députés** !

## 📋 **Table des Matières**

- [Code de Conduite](#code-de-conduite)
- [Comment Contribuer](#comment-contribuer)
- [Standards de Développement](#standards-de-développement)
- [Structure du Projet](#structure-du-projet)
- [Tests](#tests)
- [Documentation](#documentation)

## 📜 **Code de Conduite**

Ce projet adhère au [Contributor Covenant](https://www.contributor-covenant.org/). En participant, vous vous engagez à respecter ce code.

## 🚀 **Comment Contribuer**

### **1. Fork et Clone**
```bash
# Fork le repository sur GitHub
# Puis cloner votre fork
git clone https://github.com/votre-username/chambre-des-deputes.git
cd chambre-des-deputes
```

### **2. Configuration de l'Environnement**
```bash
# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Installer les dépendances
pip install -r requirements.txt
```

### **3. Créer une Branche**
```bash
# Créer une branche pour votre fonctionnalité
git checkout -b feature/ma-nouvelle-fonctionnalite

# Ou pour un bugfix
git checkout -b bugfix/correction-bug-xyz
```

### **4. Développer**
- Suivez les [standards de développement](#standards-de-développement)
- Ajoutez des tests si nécessaire
- Mettez à jour la documentation

### **5. Tester**
```bash
# Tester avec SQLite
export DB_TYPE=sqlite  # Linux/Mac
set DB_TYPE=sqlite     # Windows
python scripts/check_status.py

# Tester avec PostgreSQL (si Docker disponible)
docker compose -f docker/docker-compose-simple.yml up -d
export DB_TYPE=postgresql
python scripts/check_status.py
```

### **6. Commit et Push**
```bash
# Commit avec un message descriptif
git add .
git commit -m "feat: ajouter fonctionnalité X pour module Y"

# Push vers votre fork
git push origin feature/ma-nouvelle-fonctionnalite
```

### **7. Pull Request**
- Ouvrez une Pull Request sur GitHub
- Décrivez clairement vos changements
- Référencez les issues liées

## 🎯 **Standards de Développement**

### **Conventions de Nommage**
```python
# Variables et fonctions : snake_case
nom_variable = "valeur"
def ma_fonction():
    pass

# Classes : PascalCase
class MaClasse:
    pass

# Constantes : UPPER_CASE
MA_CONSTANTE = "valeur"
```

### **Structure des Commits**
Utilisez la convention [Conventional Commits](https://www.conventionalcommits.org/) :

```
type(scope): description

feat(deputes): ajouter recherche avancée
fix(database): corriger connexion PostgreSQL
docs(readme): mettre à jour guide installation
style(ui): améliorer thème sombre
refactor(modules): simplifier architecture
test(database): ajouter tests connexion
```

### **Types de Commits**
- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Documentation
- `style`: Formatage, style
- `refactor`: Refactoring
- `test`: Tests
- `chore`: Maintenance

### **Code Python**
```python
"""
Module de gestion des députés
Fournit les fonctionnalités CRUD pour les députés
"""

class DeputeManager:
    """Gestionnaire des opérations sur les députés"""
    
    def __init__(self, database_manager):
        """
        Initialise le gestionnaire
        
        Args:
            database_manager: Instance du gestionnaire de base de données
        """
        self.db = database_manager
    
    def ajouter_depute(self, nom: str, prenom: str, bloc: str) -> bool:
        """
        Ajoute un nouveau député
        
        Args:
            nom: Nom du député
            prenom: Prénom du député
            bloc: Bloc politique
            
        Returns:
            bool: True si succès, False sinon
            
        Raises:
            ValueError: Si les paramètres sont invalides
        """
        if not nom or not prenom:
            raise ValueError("Nom et prénom requis")
        
        # Implémentation...
        return True
```

### **Interface PyQt5**
```python
class MonWidget(QWidget):
    """Widget personnalisé avec style moderne"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.setup_style()
    
    def setup_ui(self):
        """Configure l'interface utilisateur"""
        layout = QVBoxLayout(self)
        # Configuration...
    
    def setup_style(self):
        """Applique le style moderne"""
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
        """)
```

## 🏗️ **Structure du Projet**

```
chambre-des-deputes/
├── src/                    # Code source principal
│   ├── __init__.py
│   ├── main_application.py # Application principale
│   ├── modules/           # Modules métier
│   │   ├── __init__.py
│   │   ├── depute_module.py
│   │   ├── fonctionnaire_module.py
│   │   ├── commission_module.py
│   │   └── activite_module.py
│   ├── database/          # Gestionnaires de base
│   │   ├── __init__.py
│   │   └── database_manager.py
│   ├── ui/               # Interfaces utilisateur
│   │   ├── __init__.py
│   │   └── base_window.py
│   └── utils/            # Utilitaires
│       └── __init__.py
├── config/               # Configuration
│   └── config.py
├── docker/              # Configuration Docker
│   ├── docker-compose.yml
│   ├── docker-compose-simple.yml
│   └── init_db/
├── scripts/             # Scripts de lancement
│   ├── run_app.py
│   ├── database_selector.py
│   └── *.bat
├── docs/               # Documentation
├── tests/              # Tests
├── assets/             # Ressources
└── .github/            # Configuration GitHub
```

## 🧪 **Tests**

### **Tests Unitaires**
```python
# tests/test_database.py
import pytest
from src.database.database_manager import DatabaseManager

def test_database_connection():
    """Test de connexion à la base de données"""
    db = DatabaseManager()
    assert db.test_connection() == True

def test_depute_creation():
    """Test de création d'un député"""
    # Implémentation...
    pass
```

### **Exécution des Tests**
```bash
# Tests unitaires
python -m pytest tests/

# Tests d'intégration
python scripts/check_status.py

# Tests manuels
python main.py
```

## 📚 **Documentation**

### **Docstrings**
Utilisez le format Google/NumPy :

```python
def ma_fonction(param1: str, param2: int = 0) -> bool:
    """
    Description courte de la fonction.
    
    Description plus détaillée si nécessaire.
    
    Args:
        param1: Description du paramètre 1
        param2: Description du paramètre 2 (défaut: 0)
    
    Returns:
        bool: Description de la valeur de retour
    
    Raises:
        ValueError: Quand param1 est vide
        ConnectionError: Quand la base est inaccessible
    
    Example:
        >>> ma_fonction("test", 5)
        True
    """
    pass
```

### **Documentation Markdown**
- Utilisez des titres clairs avec `#`, `##`, `###`
- Ajoutez des exemples de code avec ```python
- Incluez des captures d'écran si pertinent
- Maintenez la cohérence avec le style existant

## 🎯 **Types de Contributions**

### **🐛 Corrections de Bugs**
- Décrivez le problème clairement
- Fournissez des étapes de reproduction
- Incluez les logs d'erreur
- Testez la correction

### **✨ Nouvelles Fonctionnalités**
- Discutez d'abord dans une issue
- Suivez l'architecture existante
- Ajoutez des tests
- Mettez à jour la documentation

### **📚 Documentation**
- Améliorez la clarté
- Ajoutez des exemples
- Corrigez les fautes
- Traduisez si nécessaire

### **🎨 Interface Utilisateur**
- Respectez le thème moderne
- Testez sur différentes résolutions
- Assurez-vous de l'accessibilité
- Documentez les changements

## 🔍 **Processus de Review**

### **Critères d'Acceptation**
- [ ] Code fonctionnel et testé
- [ ] Respect des standards
- [ ] Documentation à jour
- [ ] Tests passent
- [ ] Pas de régression

### **Processus**
1. **Review automatique** : GitHub Actions
2. **Review manuelle** : Mainteneurs
3. **Tests** : Validation fonctionnelle
4. **Merge** : Intégration dans main

## 🏷️ **Labels GitHub**

- `bug` : Correction de bug
- `enhancement` : Nouvelle fonctionnalité
- `documentation` : Documentation
- `good first issue` : Bon pour débuter
- `help wanted` : Aide recherchée
- `priority-high` : Priorité haute
- `priority-low` : Priorité basse

## 📞 **Support**

### **Questions**
- Ouvrez une [Discussion GitHub](https://github.com/votre-username/chambre-des-deputes/discussions)
- Consultez la [documentation](docs/)

### **Bugs**
- Ouvrez une [Issue GitHub](https://github.com/votre-username/chambre-des-deputes/issues)
- Utilisez le template de bug report

### **Fonctionnalités**
- Ouvrez une [Issue GitHub](https://github.com/votre-username/chambre-des-deputes/issues)
- Utilisez le template de feature request

## 🎉 **Remerciements**

Merci à tous les contributeurs qui rendent ce projet possible !

### **Contributeurs Principaux**
- [@votre-username](https://github.com/votre-username) - Créateur et mainteneur

### **Comment Être Reconnu**
- Contributions significatives → Ajout dans README
- Contributions régulières → Statut de mainteneur
- Contributions exceptionnelles → Mention spéciale

---

**Merci de contribuer au développement de ce système de gestion parlementaire ! 🏛️**