-- Données d'exemple pour la Chambre des Députés
-- Exécuté après la création des tables

\c chambre_des_deputes;

-- Insertion de députés d'exemple
INSERT INTO deputes (nom_depute, prenom_depute, bloc_politique, circonscription, profession, statut) VALUES
('DIALLO', 'Mamadou', 'RPG Arc-en-Ciel', 'Conakry 1', 'Avocat', 'Actif'),
('CAMARA', 'Fatoumata', 'UFDG', 'Conakry 2', 'Médecin', 'Actif'),
('CONDE', 'Ibrahima', 'RPG Arc-en-Ciel', 'Kankan', 'Enseignant', 'Actif'),
('BARRY', 'Aminata', 'UFDG', 'Labé', 'Commerçante', 'Actif'),
('TOURE', 'Sekou', 'UFR', 'Faranah', 'Ingénieur', 'Actif'),
('SYLLA', 'Mariama', 'RPG Arc-en-Ciel', 'Kindia', 'Journaliste', 'Actif'),
('KEITA', 'Lansana', 'UFDG', 'Siguiri', 'Agriculteur', 'Actif'),
('BANGOURA', 'Hadja', 'UFR', 'Mamou', 'Sage-femme', 'Actif'),
('SOW', 'Thierno', 'RPG Arc-en-Ciel', 'Pita', 'Imam', 'Actif'),
('KABA', 'Mouctar', 'UFDG', 'Nzérékoré', 'Businessman', 'Actif');

-- Insertion de fonctionnaires d'exemple
INSERT INTO fonctionnaires (nom_fonctionnaire, matricule, grade, service, direction) VALUES
('TRAORE Moussa', 'F001', 'Directeur Général', 'Direction Générale', 'Direction Générale'),
('BALDE Aissatou', 'F002', 'Directeur', 'Ressources Humaines', 'Direction Administrative'),
('KONE Abdoulaye', 'F003', 'Chef de service', 'Comptabilité', 'Direction Financière'),
('DIAKITE Mariam', 'F004', 'Attaché d\'administration', 'Secrétariat', 'Direction Générale'),
('FOFANA Ousmane', 'F005', 'Ingénieur', 'Informatique', 'Direction Technique'),
('CISSE Fatou', 'F006', 'Conseiller', 'Juridique', 'Direction Juridique'),
('DOUMBOUYA Alpha', 'F007', 'Technicien', 'Maintenance', 'Direction Technique'),
('SOUMAH Kadiatou', 'F008', 'Secrétaire', 'Accueil', 'Direction Administrative');

-- Insertion de commissions d'exemple
INSERT INTO commissions (nom_commission, description, date_creation) VALUES
('Commission des Lois', 'Commission chargée des questions juridiques et constitutionnelles', '2023-01-15'),
('Commission des Finances', 'Commission chargée du budget et des finances publiques', '2023-01-15'),
('Commission de la Défense', 'Commission chargée des questions de défense et sécurité', '2023-01-15'),
('Commission de l\'Éducation', 'Commission chargée de l\'éducation et de la formation', '2023-01-15'),
('Commission de la Santé', 'Commission chargée des questions de santé publique', '2023-01-15'),
('Commission de l\'Agriculture', 'Commission chargée de l\'agriculture et de l\'élevage', '2023-01-15'),
('Commission des Mines', 'Commission chargée des mines et de la géologie', '2023-01-15'),
('Commission des Transports', 'Commission chargée des transports et infrastructures', '2023-01-15');

-- Attribution des présidents de commissions
UPDATE commissions SET president_id = 1 WHERE nom_commission = 'Commission des Lois';
UPDATE commissions SET president_id = 2 WHERE nom_commission = 'Commission des Finances';
UPDATE commissions SET president_id = 3 WHERE nom_commission = 'Commission de la Défense';
UPDATE commissions SET president_id = 4 WHERE nom_commission = 'Commission de l\'Éducation';
UPDATE commissions SET president_id = 5 WHERE nom_commission = 'Commission de la Santé';

-- Insertion d'activités d'exemple
INSERT INTO activites (nom_activite, type_activite, date_activite, heure_debut, heure_fin, lieu, description) VALUES
('Séance plénière ordinaire', 'Séance plénière', '2024-01-15', '09:00', '17:00', 'Hémicycle', 'Séance plénière ordinaire du lundi'),
('Réunion Commission des Lois', 'Réunion de commission', '2024-01-16', '10:00', '12:00', 'Salle Commission 1', 'Examen des projets de loi'),
('Audition Ministre Finances', 'Audition', '2024-01-17', '14:00', '16:00', 'Salle Commission 2', 'Audition du Ministre des Finances'),
('Formation parlementaires', 'Formation', '2024-01-18', '09:00', '17:00', 'Salle de formation', 'Formation sur les procédures parlementaires'),
('Cérémonie d\'ouverture', 'Cérémonie', '2024-01-19', '10:00', '12:00', 'Hémicycle', 'Cérémonie d\'ouverture de la session');

-- Liaison députés-commissions
INSERT INTO depute_commission (depute_id, commission_id, role) VALUES
(1, 1, 'Président'),
(2, 2, 'Président'),
(3, 3, 'Président'),
(4, 4, 'Président'),
(5, 5, 'Président'),
(6, 1, 'Membre'),
(7, 2, 'Membre'),
(8, 3, 'Membre'),
(9, 4, 'Membre'),
(10, 5, 'Membre');

-- Message de confirmation
SELECT 'Données d''exemple insérées avec succès!' as message;
SELECT 'Députés: ' || COUNT(*) FROM deputes;
SELECT 'Fonctionnaires: ' || COUNT(*) FROM fonctionnaires;
SELECT 'Commissions: ' || COUNT(*) FROM commissions;
SELECT 'Activités: ' || COUNT(*) FROM activites;