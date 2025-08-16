# 🏛️ Système de Gestion - Chambre des Députés

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15.9-green.svg)](https://pypi.org/project/PyQt5/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue.svg)](https://postgresql.org)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Application moderne de gestion parlementaire pour la République de Guinée**

Une solution complète et professionnelle pour la gestion des députés, fonctionnaires, commissions et activités de la Chambre des Députés, avec interface graphique moderne et support multi-base de données.

## ✨ **Fonctionnalités Principales**

### 🎯 **Interface Moderne**
- **Tableau de bord** unifié avec navigation intuitive
- **Thème professionnel** avec couleurs institutionnelles
- **Interface responsive** et ergonomique
- **Threading** pour une expérience fluide

### 👥 **Gestion Complète**
- **Députés** : CRUD complet avec statistiques par bloc politique
- **Fonctionnaires** : Gestion par service, direction et grade
- **Commissions** : Organisation avec présidents automatiques
- **Activités** : Planification d'activités parlementaires

### 🔍 **Fonctionnalités Avancées**
- **Recherche en temps réel** dans tous les modules
- **Statistiques graphiques** intégrées avec matplotlib
- **Tri interactif** des tableaux
- **Validation** des formulaires

### 🗄️ **Multi-Base de Données**
- **SQLite** : Développement rapide et déploiement simple
- **PostgreSQL** : Production avec Docker, fonctionnalités avancées
- **Migration transparente** entre les bases

## 🚀 **Installation Rapide**

### **Prérequis**
- Python 3.8+
- Docker Desktop (pour PostgreSQL)
- Git

### **1. Cloner le Repository**
```bash
git clone https://github.com/votre-username/chambre-des-deputes.git
cd chambre-des-deputes
```

### **2. Installer les Dépendances**
```bash
pip install -r requirements.txt
```

### **3. Lancer l'Application**

#### **Avec SQLite (Recommandé pour débuter)**
```bash
# Windows
scripts\run_with_sqlite.bat

# Linux/Mac
python scripts/run_app.py
```

#### **Avec PostgreSQL Docker**
```bash
# Windows
scripts\run_with_postgresql.bat

# Linux/Mac
docker compose -f docker/docker-compose-simple.yml up -d
export DB_TYPE=postgresql
python scripts/run_app.py
```

## 📊 **Captures d'Écran**

### Tableau de Bord
![Dashboard](assets/screenshots/dashboard.png)

### Module Députés
![Deputes](assets/screenshots/deputes.png)

### Statistiques
![Stats](assets/screenshots/statistics.png)

## 🏗️ **Architecture**

```
chambre-des-deputes/
├── src/                    # Code source principal
│   ├── modules/           # Modules métier
│   ├── database/          # Gestionnaires de base
│   ├── ui/               # Interfaces utilisateur
│   └── utils/            # Utilitaires
├── config/               # Configuration
├── docker/              # Configuration Docker
├── scripts/             # Scripts de lancement
├── docs/               # Documentation
└── tests/              # Tests (à développer)
```

### **Technologies Utilisées**
- **Frontend** : PyQt5 avec interface moderne
- **Backend** : Python avec architecture modulaire
- **Base de données** : SQLite / PostgreSQL
- **Containerisation** : Docker & Docker Compose
- **Graphiques** : Matplotlib intégré

## 📖 **Documentation**

- [**Guide d'Utilisation**](docs/GUIDE_UTILISATION.md) - Manuel utilisateur complet
- [**Guide Docker & SQLite**](docs/DOCKER_SQLITE_GUIDE.md) - Configuration des bases
- [**Guide PostgreSQL**](docs/POSTGRESQL_SUCCESS.md) - Setup Docker PostgreSQL
- [**Résumé du Projet**](docs/PROJECT_SUMMARY.md) - Analyse technique

## 🎯 **Utilisation**

### **Démarrage Rapide**
1. **Lancez** l'application avec le script approprié
2. **Naviguez** via le tableau de bord moderne
3. **Gérez** les députés, fonctionnaires, commissions
4. **Consultez** les statistiques en temps réel

### **Modules Disponibles**
- **👥 Députés** : 10 députés d'exemple avec blocs RPG, UFDG, UFR
- **👔 Fonctionnaires** : 3 fonctionnaires par service
- **🏛️ Commissions** : 3 commissions (Lois, Finances, Défense)
- **📅 Activités** : Planification d'activités parlementaires

## 🔧 **Configuration**

### **Variables d'Environnement**
```bash
# Type de base de données
DB_TYPE=sqlite          # ou postgresql

# Configuration PostgreSQL (si utilisé)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=chambre_des_deputes
DB_USER=admin_chambre
DB_PASSWORD=chambre_secure_2024
```

### **Fichiers de Configuration**
- `config/config.py` - Configuration principale
- `docker/docker-compose-simple.yml` - PostgreSQL Docker
- `.env` - Variables d'environnement (optionnel)

## 🐳 **Docker**

### **PostgreSQL avec Docker**
```bash
# Démarrer PostgreSQL
docker compose -f docker/docker-compose-simple.yml up -d

# Arrêter
docker compose -f docker/docker-compose-simple.yml down

# Logs
docker logs chambre_deputes_db
```

### **Informations de Connexion**
- **Host** : localhost:5432
- **Database** : chambre_des_deputes
- **User** : admin_chambre
- **Password** : chambre_secure_2024

## 🧪 **Tests**

```bash
# Tests unitaires (à développer)
python -m pytest tests/

# Test de connexion base de données
python scripts/check_status.py

# Test complet de l'application
python scripts/final_test.py
```

## 🤝 **Contribution**

Les contributions sont les bienvenues ! Voici comment contribuer :

1. **Fork** le projet
2. **Créez** une branche feature (`git checkout -b feature/AmazingFeature`)
3. **Committez** vos changements (`git commit -m 'Add AmazingFeature'`)
4. **Push** vers la branche (`git push origin feature/AmazingFeature`)
5. **Ouvrez** une Pull Request

### **Standards de Code**
- Code en français pour les commentaires métier
- Docstrings en français
- Noms de variables explicites
- Respect PEP 8

## 📝 **Changelog**

### **v2.0.0** (2024-08-16)
- ✅ Interface moderne unifiée
- ✅ Support multi-base (SQLite/PostgreSQL)
- ✅ Modules CRUD complets
- ✅ Statistiques graphiques
- ✅ Docker PostgreSQL
- ✅ Scripts de lancement automatiques

### **v1.0.0** (Version initiale)
- ✅ Modules séparés basiques
- ✅ Interface PyQt5 simple
- ✅ Base PostgreSQL uniquement

## 📄 **Licence**

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 👥 **Équipe**

- **Développement** : Équipe de développement
- **Architecture** : Conception modulaire moderne
- **Interface** : Design professionnel PyQt5
- **Base de données** : Support multi-SGBD

## 📞 **Support**

- **Issues** : [GitHub Issues](https://github.com/votre-username/chambre-des-deputes/issues)
- **Documentation** : Dossier `docs/`
- **Scripts d'aide** : Dossier `scripts/`

## 🎯 **Roadmap**

### **Version 2.1** (Prochaine)
- [ ] Tests unitaires complets
- [ ] Export Excel/PDF
- [ ] Interface web complémentaire
- [ ] API REST

### **Version 2.2** (Future)
- [ ] Authentification utilisateur
- [ ] Audit trail complet
- [ ] Notifications en temps réel
- [ ] Mobile app

## 🏆 **Remerciements**

- **République de Guinée** - Cahier des charges
- **PyQt5** - Framework interface
- **PostgreSQL** - Base de données robuste
- **Docker** - Containerisation
- **Matplotlib** - Graphiques intégrés

---

## 🚀 **Démarrage Immédiat**

```bash
# 1. Cloner
git clone https://github.com/votre-username/chambre-des-deputes.git
cd chambre-des-deputes

# 2. Installer
pip install -r requirements.txt

# 3. Lancer (Windows)
scripts\run_with_sqlite.bat

# 3. Lancer (Linux/Mac)
python scripts/run_app.py
```

**🎉 Votre système de gestion parlementaire est prêt !**

---

<div align="center">

**Développé avec ❤️ pour la modernisation de la gestion parlementaire**

[⭐ Star ce projet](https://github.com/votre-username/chambre-des-deputes) • [🐛 Reporter un bug](https://github.com/votre-username/chambre-des-deputes/issues) • [💡 Suggérer une fonctionnalité](https://github.com/votre-username/chambre-des-deputes/issues)

</div>