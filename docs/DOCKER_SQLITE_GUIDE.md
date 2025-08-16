# 🗄️ GUIDE BASES DE DONNÉES - PostgreSQL Docker & SQLite

## 🎯 Vue d'Ensemble

Votre application supporte maintenant **deux types de bases de données** :

### 🐳 **PostgreSQL avec Docker** (Recommandé pour production)
- Base de données professionnelle et robuste
- Interface pgAdmin incluse
- Données persistantes
- Haute performance

### 📁 **SQLite** (Parfait pour développement/test)
- Aucune installation requise
- Fichier local simple
- Démarrage immédiat
- Idéal pour tests et développement

## 🚀 DÉMARRAGE RAPIDE

### Option 1 : Sélecteur Automatique (Recommandé)
```bash
python database_selector.py
```
Ce script vous guide pour choisir et configurer votre base de données.

### Option 2 : Configuration Manuelle

#### Pour SQLite (Le plus simple)
```bash
# 1. Définir le type de base de données
set DB_TYPE=sqlite

# 2. Lancer l'application
python launch_clean.py
```

#### Pour PostgreSQL avec Docker
```bash
# 1. Définir le type de base de données
set DB_TYPE=postgresql

# 2. Démarrer Docker
python docker_setup.py

# 3. Lancer l'application
python launch_clean.py
```

## 🐳 CONFIGURATION POSTGRESQL AVEC DOCKER

### Prérequis
- Docker Desktop installé et démarré
- 2 GB d'espace disque libre

### Démarrage Automatique
```bash
python docker_setup.py
```

### Démarrage Manuel
```bash
# 1. Démarrer les containers
docker compose up -d

# 2. Vérifier que PostgreSQL est prêt
docker exec chambre_deputes_db pg_isready -U admin_chambre

# 3. Tester la connexion
python -c "from database_manager_multi import DatabaseManager; print('OK' if DatabaseManager().test_connection() else 'ERREUR')"
```

### Informations de Connexion
```
Host: localhost
Port: 5432
Database: chambre_des_deputes
User: admin_chambre
Password: chambre_secure_2024
```

### Interface pgAdmin
- **URL**: http://localhost:8080
- **Email**: admin@chambre.gov
- **Password**: admin123

### Commandes Docker Utiles
```bash
# Voir les containers actifs
docker ps

# Arrêter les containers
docker compose down

# Redémarrer les containers
docker compose restart

# Voir les logs PostgreSQL
docker logs chambre_deputes_db

# Sauvegarder la base
docker exec chambre_deputes_db pg_dump -U admin_chambre chambre_des_deputes > backup.sql

# Restaurer une sauvegarde
docker exec -i chambre_deputes_db psql -U admin_chambre chambre_des_deputes < backup.sql
```

## 📁 CONFIGURATION SQLITE

### Avantages
- ✅ Aucune installation requise
- ✅ Fichier unique portable
- ✅ Démarrage instantané
- ✅ Parfait pour développement

### Configuration
```bash
# Option 1: Variable d'environnement
set DB_TYPE=sqlite

# Option 2: Modifier config.py
DATABASE_TYPE = 'sqlite'
```

### Fichier de Base de Données
- **Nom**: `chambre_des_deputes.db`
- **Emplacement**: Répertoire du projet
- **Taille**: ~50 KB (avec données d'exemple)

### Gestion SQLite
```bash
# Voir les tables
sqlite3 chambre_des_deputes.db ".tables"

# Voir le contenu d'une table
sqlite3 chambre_des_deputes.db "SELECT * FROM deputes;"

# Sauvegarder
copy chambre_des_deputes.db backup_$(date +%Y%m%d).db

# Interface graphique (optionnel)
# Installez DB Browser for SQLite depuis https://sqlitebrowser.org/
```

## ⚖️ COMPARAISON DES OPTIONS

| Critère | PostgreSQL Docker | SQLite |
|---------|-------------------|--------|
| **Installation** | Docker requis | Aucune |
| **Démarrage** | ~30 secondes | Instantané |
| **Performance** | Excellente | Très bonne |
| **Fonctionnalités** | Complètes | Basiques |
| **Interface Admin** | pgAdmin inclus | Outils tiers |
| **Sauvegarde** | Scripts SQL | Copie fichier |
| **Multi-utilisateurs** | Oui | Non |
| **Production** | Recommandé | Non recommandé |
| **Développement** | Excellent | Parfait |

## 🔧 DÉPANNAGE

### Problèmes PostgreSQL Docker

#### Container ne démarre pas
```bash
# Vérifier Docker
docker --version
docker info

# Voir les erreurs
docker compose logs postgres

# Redémarrer proprement
docker compose down
docker compose up -d
```

#### Port 5432 occupé
```bash
# Voir qui utilise le port
netstat -an | findstr 5432

# Changer le port dans docker-compose.yml
ports:
  - "5433:5432"  # Utiliser 5433 au lieu de 5432
```

#### Problème de permissions
```bash
# Supprimer les volumes et recréer
docker compose down -v
docker compose up -d
```

### Problèmes SQLite

#### Fichier de base corrompue
```bash
# Vérifier l'intégrité
sqlite3 chambre_des_deputes.db "PRAGMA integrity_check;"

# Recréer la base
del chambre_des_deputes.db
python -c "from database_manager_multi import DatabaseManager; DatabaseManager()"
```

#### Permissions de fichier
```bash
# Vérifier les permissions
dir chambre_des_deputes.db

# Donner les permissions complètes
attrib -r chambre_des_deputes.db
```

## 🔄 MIGRATION ENTRE BASES DE DONNÉES

### De SQLite vers PostgreSQL
```bash
# 1. Exporter les données SQLite
python -c "
from database_manager_multi import DatabaseManager
import os
os.environ['DB_TYPE'] = 'sqlite'
db = DatabaseManager()
# Export logic here
"

# 2. Configurer PostgreSQL
python docker_setup.py

# 3. Importer dans PostgreSQL
# (Script de migration à développer)
```

### De PostgreSQL vers SQLite
```bash
# 1. Exporter PostgreSQL
docker exec chambre_deputes_db pg_dump -U admin_chambre --data-only chambre_des_deputes > data.sql

# 2. Configurer SQLite
set DB_TYPE=sqlite

# 3. Adapter et importer
# (Conversion manuelle nécessaire)
```

## 📊 DONNÉES D'EXEMPLE

Les deux bases de données sont automatiquement initialisées avec des données d'exemple :

### Députés (5 exemples)
- DIALLO Mamadou (RPG Arc-en-Ciel, Conakry 1)
- CAMARA Fatoumata (UFDG, Conakry 2)
- CONDE Ibrahima (RPG Arc-en-Ciel, Kankan)
- BARRY Aminata (UFDG, Labé)
- TOURE Sekou (UFR, Faranah)

### Fonctionnaires (3 exemples)
- TRAORE Moussa (Directeur Général)
- BALDE Aissatou (Directeur RH)
- KONE Abdoulaye (Chef service Comptabilité)

### Commissions (3 exemples)
- Commission des Lois
- Commission des Finances
- Commission de la Défense

## 🎯 RECOMMANDATIONS

### Pour le Développement
```bash
# Utilisez SQLite pour un démarrage rapide
set DB_TYPE=sqlite
python launch_clean.py
```

### Pour les Tests
```bash
# PostgreSQL pour tester les fonctionnalités complètes
python docker_setup.py
python launch_clean.py
```

### Pour la Production
```bash
# PostgreSQL avec configuration sécurisée
# Modifiez les mots de passe dans docker-compose.yml
# Utilisez des volumes persistants
# Configurez les sauvegardes automatiques
```

## 🆘 SUPPORT

### Vérification Rapide
```bash
# Tester la configuration actuelle
python database_selector.py
# Choisir option 3 pour voir l'état actuel
```

### Scripts Utiles
- `database_selector.py` - Choisir et configurer la base
- `docker_setup.py` - Configuration PostgreSQL Docker
- `check_status.py` - Vérification complète du système

### Logs et Debugging
```bash
# Logs application
python launch_clean.py  # Voir les messages dans la console

# Logs Docker
docker logs chambre_deputes_db
docker logs chambre_pgadmin
```

---

**🎉 Votre application est maintenant flexible et peut utiliser la base de données qui convient le mieux à votre situation !**