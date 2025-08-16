--- Script d'initialisation de la base de données Chambre des Députés
-- Exécuté automatiquement au démarrage du container PostgreSQL

-- Création de la base de données (déjà créée par les variables d'environnement)
-- CREATE DATABASE chambre_des_deputes;

-- Connexion à la base de données
\c chambre_des_deputes;

-- Table des Députés
CREATE TABLE IF NOT EXISTS deputes (
    id_depute SERIAL PRIMARY KEY,
    nom_depute VARCHAR(100) NOT NULL,
    prenom_depute VARCHAR(100),
    date_naissance DATE,
    lieu_naissance VARCHAR(100),
    profession VARCHAR(100),
    bloc_politique VARCHAR(50),
    circonscription VARCHAR(100),
    telephone VARCHAR(20),
    email VARCHAR(100),
    adresse TEXT,
    date_election DATE,
    statut VARCHAR(20) DEFAULT 'Actif',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table des Fonctionnaires
CREATE TABLE IF NOT EXISTS fonctionnaires (
    id_fonctionnaire SERIAL PRIMARY KEY,
    nom_fonctionnaire VARCHAR(100) NOT NULL,
    matricule VARCHAR(50) UNIQUE,
    grade VARCHAR(100),
    service VARCHAR(100),
    direction VARCHAR(100),
    structure VARCHAR(100),
    telephone VARCHAR(20),
    email VARCHAR(100),
    date_embauche DATE,
    statut VARCHAR(20) DEFAULT 'Actif',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table des Commissions
CREATE TABLE IF NOT EXISTS commissions (
    id_commission SERIAL PRIMARY KEY,
    nom_commission VARCHAR(200) NOT NULL,
    description TEXT,
    date_creation DATE,
    president_id INTEGER REFERENCES deputes(id_depute),
    vice_president_id INTEGER REFERENCES deputes(id_depute),
    rapporteur_id INTEGER REFERENCES deputes(id_depute),
    statut VARCHAR(20) DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table des Activités
CREATE TABLE IF NOT EXISTS activites (
    id_activite SERIAL PRIMARY KEY,
    nom_activite VARCHAR(200) NOT NULL,
    type_activite VARCHAR(100),
    date_activite DATE,
    heure_debut TIME,
    heure_fin TIME,
    lieu VARCHAR(200),
    description TEXT,
    statut VARCHAR(50) DEFAULT 'Planifiée',
    commission_id INTEGER REFERENCES commissions(id_commission),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table des Audiences
CREATE TABLE IF NOT EXISTS audiences (
    id_audience SERIAL PRIMARY KEY,
    nom_audience VARCHAR(200) NOT NULL,
    type_audience VARCHAR(100),
    date_audience DATE,
    heure_debut TIME,
    heure_fin TIME,
    lieu VARCHAR(200),
    description TEXT,
    commission_id INTEGER REFERENCES commissions(id_commission),
    statut VARCHAR(50) DEFAULT 'Programmée',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table des Propositions
CREATE TABLE IF NOT EXISTS propositions (
    id_proposition SERIAL PRIMARY KEY,
    titre_proposition VARCHAR(300) NOT NULL,
    type_proposition VARCHAR(100),
    date_depot DATE,
    auteur_principal_id INTEGER REFERENCES deputes(id_depute),
    commission_id INTEGER REFERENCES commissions(id_commission),
    statut VARCHAR(50) DEFAULT 'Déposée',
    resume TEXT,
    texte_integral TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table des Visites
CREATE TABLE IF NOT EXISTS visites (
    id_visite SERIAL PRIMARY KEY,
    nom_visite VARCHAR(200) NOT NULL,
    type_visite VARCHAR(100),
    date_visite DATE,
    heure_debut TIME,
    heure_fin TIME,
    lieu_depart VARCHAR(200),
    lieu_destination VARCHAR(200),
    description TEXT,
    responsable_id INTEGER REFERENCES deputes(id_depute),
    statut VARCHAR(50) DEFAULT 'Planifiée',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table de liaison Députés-Commissions (Many-to-Many)
CREATE TABLE IF NOT EXISTS depute_commission (
    id SERIAL PRIMARY KEY,
    depute_id INTEGER REFERENCES deputes(id_depute) ON DELETE CASCADE,
    commission_id INTEGER REFERENCES commissions(id_commission) ON DELETE CASCADE,
    role VARCHAR(50) DEFAULT 'Membre',
    date_nomination DATE DEFAULT CURRENT_DATE,
    UNIQUE(depute_id, commission_id)
);

-- Index pour améliorer les performances
CREATE INDEX IF NOT EXISTS idx_deputes_bloc ON deputes(bloc_politique);
CREATE INDEX IF NOT EXISTS idx_deputes_statut ON deputes(statut);
CREATE INDEX IF NOT EXISTS idx_fonctionnaires_service ON fonctionnaires(service);
CREATE INDEX IF NOT EXISTS idx_fonctionnaires_direction ON fonctionnaires(direction);
CREATE INDEX IF NOT EXISTS idx_activites_date ON activites(date_activite);
CREATE INDEX IF NOT EXISTS idx_activites_type ON activites(type_activite);
CREATE INDEX IF NOT EXISTS idx_commissions_statut ON commissions(statut);

-- Triggers pour mettre à jour updated_at automatiquement
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Application des triggers
CREATE TRIGGER update_deputes_updated_at BEFORE UPDATE ON deputes 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_fonctionnaires_updated_at BEFORE UPDATE ON fonctionnaires 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_commissions_updated_at BEFORE UPDATE ON commissions 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_activites_updated_at BEFORE UPDATE ON activites 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Message de confirmation
SELECT 'Base de données Chambre des Députés initialisée avec succès!' as message;