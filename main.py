#!/usr/bin/env python3
"""
Lanceur principal pour l'application Chambre des Députés
"""
import sys
import os

# Ajouter le répertoire racine au path Python
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Ajouter aussi le dossier parent pour les imports relatifs
parent_dir = os.path.dirname(project_root)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

if __name__ == "__main__":
    # Changer le répertoire de travail vers la racine du projet
    os.chdir(project_root)
    
    from scripts.run_app import main
    main()
