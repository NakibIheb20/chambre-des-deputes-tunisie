# Système de Gestion - Chambre des Députés

## 📋 Description

Système de gestion moderne pour la Chambre des Députés développé avec PyQt5 et PostgreSQL. Cette application permet la gestion complète des données parlementaires incluant les députés, fonctionnaires, commissions, activités, audiences, propositions et visites.

## ✨ Fonctionnalités Améliorées

### 🎨 Interface Utilisateur Moderne
- **Navigation unifiée** avec sidebar moderne
- **Thème cohérent** avec couleurs et styles personnalisés
- **Interface responsive** adaptée aux différentes tailles d'écran
- **Tableaux interactifs** avec tri et recherche
- **Formulaires intuitifs** avec validation en temps réel

### 🔧 Architecture Améliorée
- **Classes de base réutilisables** pour éviter la duplication de code
- **Gestionnaire de base de données** avec pool de connexions
- **Threading** pour les opérations longues (interface non-bloquante)
- **Gestion d'erreurs robuste** avec logging
- **Configuration centralisée** facilement modifiable

### 📊 Fonctionnalités Avancées
- **Statistiques en temps réel** avec graphiques
- **Recherche avancée** dans tous les modules
- **Export de données** (à implémenter)
- **Sauvegarde automatique** des modifications
- **Historique des actions** (à implémenter)

## 🚀 Installation

### Prérequis
- Python 3.8 ou supérieur
- PostgreSQL 12 ou supérieur
- Git (optionnel)

### Étapes d'installation

1. **Cloner ou télécharger le projet**
   ```bash
   git clone <repository-url>
   cd QT5_Project_Chambre_Des_Députés_crud
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer la base de données**
   - Créer une base de données PostgreSQL nommée `Chambre_des_deputes`
   - Modifier les paramètres de connexion dans `config.py` si nécessaire
   - Ou utiliser des variables d'environnement :
     ```bash
     set DB_HOST=localhost
     set DB_USER=postgres
     set DB_PASSWORD=votre_mot_de_passe
     set DB_NAME=Chambre_des_deputes
     set DB_PORT=5432
     ```

5. **Lancer l'application**
   ```bash
   python main_application.py
   ```

## 📁 Structure du Projet

```
QT5_Project_Chambre_Des_Députés_crud/
├── main_application.py          # Application principale avec navigation
├── config.py                    # Configuration centralisée
├── database_manager.py          # Gestionnaire de base de données amélioré
├── base_window.py              # Classes de base réutilisables
├── depute_improved.py          # Module députés amélioré
├── fonctionnaire_improved.py   # Module fonctionnaires amélioré
├── requirements.txt            # Dépendances Python
├── README.md                   # Documentation
│
├── Legacy Files/               # Anciens fichiers (référence)
├── ├── depute.py              # Ancien module députés
├── ├── fonctionnaire.py       # Ancien module fonctionnaires
├── ├── commission.py          # Ancien module commissions
├── ├── connect_db.py          # Ancienne connexion DB
├── └── ...                    # Autres anciens fichiers
│
├── interface qt_designer/      # Fichiers Qt Designer
├── interface qt_designer_python/ # Captures d'écran
└── Image_Intefaces/           # Images des interfaces
```

## 🎯 Modules Disponibles

### ✅ Implémentés
- **🏠 Tableau de bord** - Vue d'ensemble avec statistiques
- **👥 Députés** - Gestion complète des députés avec statistiques par bloc
- **👔 Fonctionnaires** - Gestion des fonctionnaires par service/direction

### 🚧 En cours de développement
- **🏛️ Commissions** - Gestion des commissions parlementaires
- **📅 Activités** - Suivi des activités parlementaires
- **🎤 Audiences** - Gestion des audiences
- **📋 Propositions** - Suivi des propositions de loi
- **🚶 Visites** - Gestion des visites

## 🔧 Configuration

### Base de données
Modifiez le fichier `config.py` pour adapter la configuration :

```python
DATABASE_CONFIG = {
    'database': 'Chambre_des_deputes',
    'host': 'localhost',
    'user': 'postgres',
    'password': 'votre_mot_de_passe',
    'port': '5432'
}
```

### Interface utilisateur
Personnalisez les couleurs et styles dans `config.py` :

```python
COLORS = {
    'primary': '#2E86AB',      # Bleu principal
    'secondary': '#A23B72',    # Violet secondaire
    'success': '#F18F01',      # Orange succès
    # ...
}
```

## 🚀 Utilisation

### Lancement de l'application
```bash
python main_application.py
```

### Navigation
- Utilisez la **sidebar gauche** pour naviguer entre les modules
- Le **tableau de bord** affiche les statistiques générales
- Chaque module offre des fonctionnalités **CRUD complètes**

### Fonctionnalités communes
- **Recherche** : Utilisez la barre de recherche en haut de chaque module
- **Tri** : Cliquez sur les en-têtes de colonnes pour trier
- **Sélection** : Cliquez sur une ligne pour la sélectionner
- **Formulaires** : Utilisez les boutons Ajouter/Modifier/Supprimer

## 🔍 Comparaison Ancien vs Nouveau

### Ancien Système
- ❌ Modules séparés sans navigation unifiée
- ❌ Code dupliqué dans chaque module
- ❌ Interface basique sans thème cohérent
- ❌ Gestion d'erreurs limitée
- ❌ Pas de threading (interface bloquante)
- ❌ Configuration dispersée

### Nouveau Système
- ✅ Application unifiée avec navigation moderne
- ✅ Architecture modulaire avec classes de base
- ✅ Interface moderne avec thème cohérent
- ✅ Gestion d'erreurs robuste avec logging
- ✅ Threading pour interface non-bloquante
- ✅ Configuration centralisée
- ✅ Statistiques et graphiques intégrés
- ✅ Recherche avancée dans tous les modules

## 🛠️ Développement

### Ajouter un nouveau module
1. Créer une classe héritant de `BaseWindow`
2. Définir le repository correspondant
3. Implémenter les méthodes `create_form()`, `populate_form()`, `get_form_data()`
4. Ajouter le module dans `main_application.py`

### Structure d'un module type
```python
from base_window import BaseWindow
from database_manager import BaseRepository

class MonModuleWindow(BaseWindow):
    def __init__(self):
        repository = MonRepository()
        columns = ['id', 'nom', 'description']
        super().__init__("Mon Module", repository, columns)
    
    def create_form(self):
        # Créer le formulaire
        pass
    
    def populate_form(self, record):
        # Remplir le formulaire
        pass
    
    def get_form_data(self):
        # Récupérer les données du formulaire
        pass
```

## 🐛 Dépannage

### Erreurs communes

1. **Erreur de connexion à la base de données**
   - Vérifiez que PostgreSQL est démarré
   - Vérifiez les paramètres de connexion dans `config.py`
   - Assurez-vous que la base de données existe

2. **Module PyQt5 non trouvé**
   ```bash
   pip install PyQt5==5.15.9
   ```

3. **Erreur psycopg2**
   ```bash
   pip install psycopg2-binary==2.9.7
   ```

### Logs
Les logs sont affichés dans la console. Pour plus de détails, modifiez le niveau de logging dans les fichiers Python.

## 📈 Améliorations Futures

- [ ] **Export de données** (Excel, PDF, CSV)
- [ ] **Import de données** depuis fichiers
- [ ] **Rapports avancés** avec templates
- [ ] **Authentification utilisateur** avec rôles
- [ ] **Historique des modifications** avec audit trail
- [ ] **Notifications** en temps réel
- [ ] **API REST** pour intégration externe
- [ ] **Version web** avec Django/Flask
- [ ] **Application mobile** complémentaire
- [ ] **Sauvegarde automatique** cloud

## 👥 Contribution

Pour contribuer au projet :
1. Fork le repository
2. Créer une branche feature (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit les changements (`git commit -am 'Ajout nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Créer une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Support

Pour toute question ou problème :
- Créer une issue sur GitHub
- Contacter l'équipe de développement
- Consulter la documentation technique

---

**Développé avec ❤️ pour la Chambre des Députés**