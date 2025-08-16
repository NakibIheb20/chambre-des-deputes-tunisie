"""
Enhanced database manager supporting both PostgreSQL and SQLite
"""
import sqlite3
import psycopg2
import psycopg2.pool
import logging
import os
from contextlib import contextmanager
from typing import Dict, List, Any, Optional, Union
from config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    """Enhanced database manager supporting PostgreSQL and SQLite"""
    
    def __init__(self):
        self.db_type = Config.DATABASE_TYPE
        self.config = Config.DATABASE_CONFIG
        self._connection_pool = None
        self._sqlite_connection = None
        
        if self.db_type == 'postgresql':
            self._init_postgresql()
        else:
            self._init_sqlite()
    
    def _init_postgresql(self):
        """Initialize PostgreSQL connection pool"""
        try:
            self._connection_pool = psycopg2.pool.SimpleConnectionPool(
                1, 20,
                database=self.config['database'],
                host=self.config['host'],
                user=self.config['user'],
                password=self.config['password'],
                port=self.config['port']
            )
            logger.info("PostgreSQL connection pool created successfully")
        except Exception as e:
            logger.error(f"Error creating PostgreSQL connection pool: {e}")
            raise
    
    def _init_sqlite(self):
        """Initialize SQLite database"""
        try:
            db_path = self.config['database']
            # Create database file if it doesn't exist
            if not os.path.exists(db_path):
                self._create_sqlite_tables()
            logger.info(f"SQLite database initialized: {db_path}")
        except Exception as e:
            logger.error(f"Error initializing SQLite database: {e}")
            raise
    
    def _create_sqlite_tables(self):
        """Create SQLite tables"""
        create_tables_sql = """
        -- Table des Députés
        CREATE TABLE IF NOT EXISTS deputes (
            id_depute INTEGER PRIMARY KEY AUTOINCREMENT,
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
            id_fonctionnaire INTEGER PRIMARY KEY AUTOINCREMENT,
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
            id_commission INTEGER PRIMARY KEY AUTOINCREMENT,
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
            id_activite INTEGER PRIMARY KEY AUTOINCREMENT,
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
            id_audience INTEGER PRIMARY KEY AUTOINCREMENT,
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
            id_proposition INTEGER PRIMARY KEY AUTOINCREMENT,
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
            id_visite INTEGER PRIMARY KEY AUTOINCREMENT,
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

        -- Table de liaison Députés-Commissions
        CREATE TABLE IF NOT EXISTS depute_commission (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            depute_id INTEGER REFERENCES deputes(id_depute) ON DELETE CASCADE,
            commission_id INTEGER REFERENCES commissions(id_commission) ON DELETE CASCADE,
            role VARCHAR(50) DEFAULT 'Membre',
            date_nomination DATE DEFAULT CURRENT_DATE,
            UNIQUE(depute_id, commission_id)
        );
        """
        
        # Insert sample data
        sample_data_sql = """
        -- Données d'exemple pour SQLite
        INSERT OR IGNORE INTO deputes (nom_depute, prenom_depute, bloc_politique, circonscription, profession) VALUES
        ('DIALLO', 'Mamadou', 'RPG Arc-en-Ciel', 'Conakry 1', 'Avocat'),
        ('CAMARA', 'Fatoumata', 'UFDG', 'Conakry 2', 'Médecin'),
        ('CONDE', 'Ibrahima', 'RPG Arc-en-Ciel', 'Kankan', 'Enseignant'),
        ('BARRY', 'Aminata', 'UFDG', 'Labé', 'Commerçante'),
        ('TOURE', 'Sekou', 'UFR', 'Faranah', 'Ingénieur');

        INSERT OR IGNORE INTO fonctionnaires (nom_fonctionnaire, matricule, grade, service, direction) VALUES
        ('TRAORE Moussa', 'F001', 'Directeur Général', 'Direction Générale', 'Direction Générale'),
        ('BALDE Aissatou', 'F002', 'Directeur', 'Ressources Humaines', 'Direction Administrative'),
        ('KONE Abdoulaye', 'F003', 'Chef de service', 'Comptabilité', 'Direction Financière');

        INSERT OR IGNORE INTO commissions (nom_commission, description, date_creation) VALUES
        ('Commission des Lois', 'Commission chargée des questions juridiques', '2023-01-15'),
        ('Commission des Finances', 'Commission chargée du budget', '2023-01-15'),
        ('Commission de la Défense', 'Commission chargée de la défense', '2023-01-15');
        """
        
        try:
            with sqlite3.connect(self.config['database']) as conn:
                cursor = conn.cursor()
                # Execute table creation
                cursor.executescript(create_tables_sql)
                # Execute sample data insertion
                cursor.executescript(sample_data_sql)
                conn.commit()
                logger.info("SQLite tables and sample data created successfully")
        except Exception as e:
            logger.error(f"Error creating SQLite tables: {e}")
            raise
    
    @contextmanager
    def get_connection(self):
        """Get database connection (PostgreSQL or SQLite)"""
        if self.db_type == 'postgresql':
            connection = self._connection_pool.getconn()
            try:
                yield connection
            finally:
                self._connection_pool.putconn(connection)
        else:
            connection = sqlite3.connect(self.config['database'])
            connection.row_factory = sqlite3.Row  # Enable column access by name
            try:
                yield connection
            finally:
                connection.close()
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                if self.db_type == 'postgresql':
                    cursor.execute("SELECT 1")
                else:
                    cursor.execute("SELECT 1")
                cursor.fetchone()
                logger.info(f"{self.db_type.upper()} connection test successful")
                return True
        except Exception as e:
            logger.error(f"{self.db_type.upper()} connection test failed: {e}")
            return False
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Execute SELECT query and return results"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params or ())
                
                if self.db_type == 'postgresql':
                    columns = [desc[0] for desc in cursor.description]
                    results = [dict(zip(columns, row)) for row in cursor.fetchall()]
                else:
                    results = [dict(row) for row in cursor.fetchall()]
                
                return results
        except Exception as e:
            logger.error(f"Query execution error: {e}")
            raise
    
    def execute_non_query(self, query: str, params: tuple = None) -> int:
        """Execute INSERT/UPDATE/DELETE query and return affected rows"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params or ())
                conn.commit()
                return cursor.rowcount
        except Exception as e:
            logger.error(f"Non-query execution error: {e}")
            raise
    
    def close_all_connections(self):
        """Close all database connections"""
        try:
            if self.db_type == 'postgresql' and self._connection_pool:
                self._connection_pool.closeall()
                logger.info("PostgreSQL connection pool closed")
            elif self.db_type == 'sqlite' and self._sqlite_connection:
                self._sqlite_connection.close()
                logger.info("SQLite connection closed")
        except Exception as e:
            logger.error(f"Error closing connections: {e}")

# Repository classes remain the same but use the new DatabaseManager
class BaseRepository:
    """Base repository class for common database operations"""
    
    def __init__(self, table_name: str, id_column: str):
        self.db = DatabaseManager()
        self.table_name = table_name
        self.id_column = id_column
    
    def get_all(self) -> List[Dict[str, Any]]:
        """Get all records from table"""
        query = f"SELECT * FROM {self.table_name} ORDER BY {self.id_column}"
        return self.db.execute_query(query)
    
    def get_by_id(self, record_id: int) -> Optional[Dict[str, Any]]:
        """Get record by ID"""
        query = f"SELECT * FROM {self.table_name} WHERE {self.id_column} = %s"
        if self.db.db_type == 'sqlite':
            query = query.replace('%s', '?')
        
        results = self.db.execute_query(query, (record_id,))
        return results[0] if results else None
    
    def create(self, data: Dict[str, Any]) -> int:
        """Create new record"""
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['%s'] * len(data))
        if self.db.db_type == 'sqlite':
            placeholders = ', '.join(['?'] * len(data))
        
        query = f"INSERT INTO {self.table_name} ({columns}) VALUES ({placeholders})"
        return self.db.execute_non_query(query, tuple(data.values()))
    
    def update(self, record_id: int, data: Dict[str, Any]) -> int:
        """Update existing record"""
        set_clause = ', '.join([f"{k} = %s" for k in data.keys()])
        if self.db.db_type == 'sqlite':
            set_clause = ', '.join([f"{k} = ?" for k in data.keys()])
        
        query = f"UPDATE {self.table_name} SET {set_clause} WHERE {self.id_column} = %s"
        if self.db.db_type == 'sqlite':
            query = query.replace('%s', '?')
        
        params = tuple(data.values()) + (record_id,)
        return self.db.execute_non_query(query, params)
    
    def delete(self, record_id: int) -> int:
        """Delete record by ID"""
        query = f"DELETE FROM {self.table_name} WHERE {self.id_column} = %s"
        if self.db.db_type == 'sqlite':
            query = query.replace('%s', '?')
        
        return self.db.execute_non_query(query, (record_id,))
    
    def search(self, search_term: str, columns: List[str]) -> List[Dict[str, Any]]:
        """Search records in specified columns"""
        if not search_term or not columns:
            return self.get_all()
        
        conditions = []
        params = []
        
        for column in columns:
            if self.db.db_type == 'postgresql':
                conditions.append(f"{column}::text ILIKE %s")
                params.append(f"%{search_term}%")
            else:
                conditions.append(f"{column} LIKE ?")
                params.append(f"%{search_term}%")
        
        where_clause = " OR ".join(conditions)
        query = f"SELECT * FROM {self.table_name} WHERE {where_clause} ORDER BY {self.id_column}"
        
        return self.db.execute_query(query, tuple(params))
    
    def count(self) -> int:
        """Get total count of records"""
        query = f"SELECT COUNT(*) as count FROM {self.table_name}"
        result = self.db.execute_query(query)
        return result[0]['count'] if result else 0

# Specific repository classes
class DeputeRepository(BaseRepository):
    def __init__(self):
        super().__init__('deputes', 'id_depute')
    
    def get_by_bloc(self) -> List[Dict[str, Any]]:
        """Get deputies grouped by political bloc"""
        query = """
        SELECT bloc_politique, COUNT(*) as count 
        FROM deputes 
        WHERE statut = 'Actif'
        GROUP BY bloc_politique 
        ORDER BY count DESC
        """
        return self.db.execute_query(query)

class FonctionnaireRepository(BaseRepository):
    def __init__(self):
        super().__init__('fonctionnaires', 'id_fonctionnaire')

class CommissionRepository(BaseRepository):
    def __init__(self):
        super().__init__('commissions', 'id_commission')
    
    def get_commission_presidents(self) -> List[Dict[str, Any]]:
        """Get commissions with their presidents"""
        query = """
        SELECT c.nom_commission, d.nom_depute, d.prenom_depute
        FROM commissions c
        LEFT JOIN deputes d ON c.president_id = d.id_depute
        WHERE c.statut = 'Active'
        ORDER BY c.nom_commission
        """
        return self.db.execute_query(query)

class ActiviteRepository(BaseRepository):
    def __init__(self):
        super().__init__('activites', 'id_activite')

class AudienceRepository(BaseRepository):
    def __init__(self):
        super().__init__('audiences', 'id_audience')

class PropositionRepository(BaseRepository):
    def __init__(self):
        super().__init__('propositions', 'id_proposition')

class VisiteRepository(BaseRepository):
    def __init__(self):
        super().__init__('visites', 'id_visite')