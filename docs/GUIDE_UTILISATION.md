# 🎯 GUIDE D'UTILISATION - APPLICATION CHAMBRE DES DÉPUTÉS

## 🚀 **LANCEMENT DE L'APPLICATION**

### **Option 1 : Scripts Automatiques (Recommandé)**

#### **Avec PostgreSQL Docker**
```bash
# Double-cliquez sur :
run_with_postgresql.bat
```
- ✅ Démarre automatiquement PostgreSQL si nécessaire
- ✅ Configure l'application pour PostgreSQL
- ✅ Lance l'interface utilisateur
- ✅ L'application reste ouverte jusqu'à fermeture manuelle

#### **Avec SQLite**
```bash
# Double-cliquez sur :
run_with_sqlite.bat
```
- ✅ Configure l'application pour SQLite
- ✅ Lance l'interface utilisateur immédiatement
- ✅ Aucune configuration Docker requise

### **Option 2 : Lancement Manuel**

#### **PostgreSQL**
```bash
# 1. Démarrer PostgreSQL (si pas déjà fait)
docker compose -f docker-compose-simple.yml up -d

# 2. Configurer et lancer
set DB_TYPE=postgresql
python run_app.py
```

#### **SQLite**
```bash
# Configurer et lancer
set DB_TYPE=sqlite
python run_app.py
```

### **Option 3 : Sélecteur Interactif**
```bash
# Choisir la base de données puis lancer
python database_selector.py
python run_app.py
```

## 🖥️ **UTILISATION DE L'INTERFACE**

### **🏠 Tableau de Bord**
- **Vue d'ensemble** des statistiques générales
- **Navigation rapide** vers tous les modules
- **Cartes informatives** avec données en temps réel

### **👥 Module Députés**
#### **Onglet Gestion**
- ✅ **Ajouter** un nouveau député
- ✅ **Modifier** les informations existantes
- ✅ **Supprimer** un député
- ✅ **Rechercher** par nom, prénom, ou bloc politique
- ✅ **Trier** par colonnes (clic sur en-tête)

#### **Onglet Statistiques**
- 📊 **Graphique** de répartition par bloc politique
- 📈 **Statistiques** détaillées
- 🔄 **Mise à jour** automatique des données

### **👔 Module Fonctionnaires**
- ✅ **Gestion complète** par service et direction
- ✅ **Grades hiérarchiques** prédéfinis
- ✅ **Matricules** automatiques
- ✅ **Recherche avancée** multi-critères

### **🏛️ Module Commissions**
- ✅ **Création** de nouvelles commissions
- ✅ **Attribution automatique** des présidents
- ✅ **Gestion** des descriptions et dates
- ✅ **Statistiques** par commission

### **📅 Module Activités**
- ✅ **Planification** d'activités parlementaires
- ✅ **Gestion** des horaires et types
- ✅ **Calendrier** intégré
- ✅ **Suivi** des activités

## 🔧 **FONCTIONNALITÉS AVANCÉES**

### **🔍 Recherche en Temps Réel**
- Tapez dans la barre de recherche
- Résultats instantanés pendant la frappe
- Recherche dans tous les champs pertinents

### **📊 Statistiques Dynamiques**
- Graphiques mis à jour automatiquement
- Données en temps réel
- Export possible (fonctionnalité à développer)

### **⚡ Performance Optimisée**
- Interface non-bloquante avec threading
- Pool de connexions pour PostgreSQL
- Cache intelligent des données

## 🗄️ **GESTION DES BASES DE DONNÉES**

### **Changement de Base de Données**
```bash
# Utiliser le sélecteur
python database_selector.py

# Ou manuellement
set DB_TYPE=sqlite     # ou postgresql
python run_app.py
```

### **PostgreSQL Docker**
```bash
# Démarrer
docker compose -f docker-compose-simple.yml up -d

# Arrêter
docker compose -f docker-compose-simple.yml down

# État
docker ps

# Logs
docker logs chambre_deputes_db
```

### **Sauvegarde PostgreSQL**
```bash
# Sauvegarde complète
docker exec chambre_deputes_db pg_dump -U admin_chambre chambre_des_deputes > backup.sql

# Restauration
docker exec -i chambre_deputes_db psql -U admin_chambre chambre_des_deputes < backup.sql
```

### **Sauvegarde SQLite**
```bash
# Simple copie du fichier
copy chambre_des_deputes.db backup_chambre_des_deputes.db
```

## 🎨 **PERSONNALISATION**

### **Thème et Couleurs**
- Modifiez `base_window.py` pour changer les couleurs
- Thème moderne par défaut avec couleurs professionnelles

### **Ajout de Modules**
- Suivez la structure de `depute_improved.py`
- Héritez de `BaseWindow` pour l'interface
- Utilisez `BaseRepository` pour la base de données

### **Configuration**
- Modifiez `config.py` pour les paramètres généraux
- Variables d'environnement supportées

## 🔍 **DÉPANNAGE**

### **Application ne se lance pas**
```bash
# Vérifier les dépendances
pip install -r requirements.txt

# Tester la base de données
python -c "from database_manager_multi import DatabaseManager; print('OK' if DatabaseManager().test_connection() else 'ERREUR')"
```

### **PostgreSQL ne se connecte pas**
```bash
# Vérifier Docker
docker ps

# Redémarrer PostgreSQL
docker compose -f docker-compose-simple.yml restart

# Vérifier les logs
docker logs chambre_deputes_db
```

### **Interface ne s'affiche pas**
```bash
# Vérifier PyQt5
python -c "from PyQt5.QtWidgets import QApplication; print('PyQt5 OK')"

# Réinstaller si nécessaire
pip uninstall PyQt5
pip install PyQt5==5.15.9
```

### **Données manquantes**
```bash
# Réinitialiser SQLite
del chambre_des_deputes.db
python -c "from database_manager_multi import DatabaseManager; DatabaseManager()"

# Réinitialiser PostgreSQL
docker compose -f docker-compose-simple.yml down -v
docker compose -f docker-compose-simple.yml up -d
```

## 📋 **RACCOURCIS UTILES**

### **Navigation**
- **Tab** : Naviguer entre les champs
- **Enter** : Valider un formulaire
- **Esc** : Fermer une fenêtre modale
- **Ctrl+F** : Focus sur la recherche (si disponible)

### **Gestion des Données**
- **Double-clic** : Modifier un enregistrement
- **Clic droit** : Menu contextuel (si disponible)
- **Clic sur en-tête** : Trier la colonne

## 🎯 **BONNES PRATIQUES**

### **Utilisation Quotidienne**
1. **Démarrez** avec le script approprié (`run_with_postgresql.bat` ou `run_with_sqlite.bat`)
2. **Naviguez** via le tableau de bord
3. **Utilisez la recherche** pour trouver rapidement des données
4. **Fermez proprement** l'application via la fenêtre

### **Maintenance**
1. **Sauvegardez** régulièrement vos données
2. **Vérifiez** l'état de PostgreSQL si utilisé
3. **Mettez à jour** les dépendances si nécessaire

### **Développement**
1. **Utilisez SQLite** pour les tests rapides
2. **Passez à PostgreSQL** pour les fonctionnalités avancées
3. **Consultez les logs** en cas de problème

## 📞 **SUPPORT**

### **Fichiers d'Aide**
- `README.md` - Documentation complète
- `DOCKER_SQLITE_GUIDE.md` - Guide des bases de données
- `POSTGRESQL_SUCCESS.md` - Guide PostgreSQL Docker
- `PROJECT_SUMMARY.md` - Analyse technique

### **Scripts Utiles**
- `database_selector.py` - Changer de base
- `check_status.py` - Diagnostic complet
- `docker_setup.py` - Configuration Docker

### **Commandes de Diagnostic**
```bash
# État général
python check_status.py

# Test base de données
python -c "from database_manager_multi import DatabaseManager; DatabaseManager().test_connection()"

# Version des composants
python --version
docker --version
pip show PyQt5
```

---

## 🎉 **PROFITEZ DE VOTRE APPLICATION !**

**Votre système de gestion pour la Chambre des Députés est maintenant prêt pour une utilisation professionnelle !**

### **🚀 Démarrage Rapide :**
- **PostgreSQL** : Double-cliquez sur `run_with_postgresql.bat`
- **SQLite** : Double-cliquez sur `run_with_sqlite.bat`

### **💡 Conseil :**
Commencez avec SQLite pour vous familiariser, puis passez à PostgreSQL pour une utilisation en production.

**Bonne utilisation ! 🏛️**