"""
Enhanced database manager with connection pooling and better error handling
"""
import psycopg2
from psycopg2 import pool, sql
from contextlib import contextmanager
from typing import List, Dict, Any, Optional, Tuple
import logging
from config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    """Enhanced database manager with connection pooling"""
    
    _instance = None
    _connection_pool = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._connection_pool is None:
            self._create_connection_pool()
    
    def _create_connection_pool(self):
        """Create connection pool"""
        try:
            self._connection_pool = psycopg2.pool.SimpleConnectionPool(
                1, 20,  # min and max connections
                **Config.DATABASE_CONFIG
            )
            logger.info("Database connection pool created successfully")
        except Exception as e:
            logger.error(f"Error creating connection pool: {e}")
            raise
    
    @contextmanager
    def get_connection(self):
        """Context manager for database connections"""
        connection = None
        try:
            connection = self._connection_pool.getconn()
            yield connection
        except Exception as e:
            if connection:
                connection.rollback()
            logger.error(f"Database error: {e}")
            raise
        finally:
            if connection:
                self._connection_pool.putconn(connection)
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Execute SELECT query and return results as list of dictionaries"""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                    columns = [desc[0] for desc in cursor.description]
                    rows = cursor.fetchall()
                    return [dict(zip(columns, row)) for row in rows]
        except Exception as e:
            logger.error(f"Error executing query: {e}")
            raise
    
    def execute_single_query(self, query: str, params: tuple = None) -> Optional[Dict[str, Any]]:
        """Execute SELECT query and return single result as dictionary"""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                    columns = [desc[0] for desc in cursor.description]
                    row = cursor.fetchone()
                    return dict(zip(columns, row)) if row else None
        except Exception as e:
            logger.error(f"Error executing single query: {e}")
            raise
    
    def execute_update(self, query: str, params: tuple = None) -> int:
        """Execute INSERT/UPDATE/DELETE query and return affected rows count"""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                    conn.commit()
                    return cursor.rowcount
        except Exception as e:
            logger.error(f"Error executing update: {e}")
            raise
    
    def execute_insert(self, query: str, params: tuple = None) -> Optional[int]:
        """Execute INSERT query and return the ID of inserted row"""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                    conn.commit()
                    # Try to get the last inserted ID
                    try:
                        return cursor.lastrowid
                    except:
                        # For PostgreSQL, use RETURNING clause or get currval
                        return None
        except Exception as e:
            logger.error(f"Error executing insert: {e}")
            raise
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("SELECT 1")
                    return True
        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return False
    
    def close_all_connections(self):
        """Close all connections in the pool"""
        if self._connection_pool:
            self._connection_pool.closeall()
            logger.info("All database connections closed")

class BaseRepository:
    """Base repository class for common database operations"""
    
    def __init__(self, table_name: str, id_column: str = 'id'):
        self.table_name = table_name
        self.id_column = id_column
        self.db = DatabaseManager()
    
    def get_all(self) -> List[Dict[str, Any]]:
        """Get all records from table"""
        query = f"SELECT * FROM {self.table_name} ORDER BY {self.id_column}"
        return self.db.execute_query(query)
    
    def get_by_id(self, record_id: int) -> Optional[Dict[str, Any]]:
        """Get single record by ID"""
        query = f"SELECT * FROM {self.table_name} WHERE {self.id_column} = %s"
        return self.db.execute_single_query(query, (record_id,))
    
    def insert(self, data: Dict[str, Any]) -> Optional[int]:
        """Insert new record"""
        columns = list(data.keys())
        placeholders = ', '.join(['%s'] * len(columns))
        columns_str = ', '.join(columns)
        
        query = f"""
            INSERT INTO {self.table_name} ({columns_str}) 
            VALUES ({placeholders}) 
            RETURNING {self.id_column}
        """
        
        try:
            with self.db.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, tuple(data.values()))
                    conn.commit()
                    result = cursor.fetchone()
                    return result[0] if result else None
        except Exception as e:
            logger.error(f"Error inserting into {self.table_name}: {e}")
            raise
    
    def update(self, record_id: int, data: Dict[str, Any]) -> int:
        """Update existing record"""
        set_clause = ', '.join([f"{col} = %s" for col in data.keys()])
        query = f"UPDATE {self.table_name} SET {set_clause} WHERE {self.id_column} = %s"
        params = tuple(list(data.values()) + [record_id])
        return self.db.execute_update(query, params)
    
    def delete(self, record_id: int) -> int:
        """Delete record by ID"""
        query = f"DELETE FROM {self.table_name} WHERE {self.id_column} = %s"
        return self.db.execute_update(query, (record_id,))
    
    def count(self) -> int:
        """Get total count of records"""
        query = f"SELECT COUNT(*) as count FROM {self.table_name}"
        result = self.db.execute_single_query(query)
        return result['count'] if result else 0
    
    def search(self, search_term: str, search_columns: List[str]) -> List[Dict[str, Any]]:
        """Search records in specified columns"""
        conditions = []
        params = []
        
        for column in search_columns:
            conditions.append(f"{column}::text ILIKE %s")
            params.append(f"%{search_term}%")
        
        where_clause = " OR ".join(conditions)
        query = f"SELECT * FROM {self.table_name} WHERE {where_clause} ORDER BY {self.id_column}"
        
        return self.db.execute_query(query, tuple(params))

# Specific repositories for each entity
class DeputeRepository(BaseRepository):
    def __init__(self):
        super().__init__('depute', 'id_depute')
    
    def get_by_bloc(self, bloc: str) -> List[Dict[str, Any]]:
        """Get deputies by bloc"""
        query = "SELECT * FROM depute WHERE bloc = %s ORDER BY nom_depute"
        return self.db.execute_query(query, (bloc,))
    
    def get_bloc_statistics(self) -> Dict[str, int]:
        """Get statistics by bloc"""
        query = """
            SELECT bloc, COUNT(*) as count 
            FROM depute 
            GROUP BY bloc 
            ORDER BY count DESC
        """
        results = self.db.execute_query(query)
        return {row['bloc']: row['count'] for row in results}

class FonctionnaireRepository(BaseRepository):
    def __init__(self):
        super().__init__('fonctionnaire', 'id_fonctionnaire')
    
    def get_by_service(self, service: str) -> List[Dict[str, Any]]:
        """Get civil servants by service"""
        query = "SELECT * FROM fonctionnaire WHERE service = %s ORDER BY nom_fonctionnaire"
        return self.db.execute_query(query, (service,))

class CommissionRepository(BaseRepository):
    def __init__(self):
        super().__init__('commission', 'id_commission')
    
    def get_commission_presidents(self) -> List[Dict[str, Any]]:
        """Get commission presidents"""
        query = """
            SELECT c.nom_commission, d.nom_depute 
            FROM commission c
            LEFT JOIN depute d ON c.id_commission = d.FK_commission 
            WHERE d.qualite LIKE 'رئيس%'
            ORDER BY c.nom_commission
        """
        return self.db.execute_query(query)

class VisiteRepository(BaseRepository):
    def __init__(self):
        super().__init__('visite', 'id_visite')

class ActiviteRepository(BaseRepository):
    def __init__(self):
        super().__init__('activite', 'id_activite')

class AudienceRepository(BaseRepository):
    def __init__(self):
        super().__init__('audience', 'id_audience')

class PropositionRepository(BaseRepository):
    def __init__(self):
        super().__init__('proposition', 'id_proposition')

# Legacy function for backward compatibility
def db_conn():
    """Legacy function - use DatabaseManager instead"""
    import psycopg2
    return psycopg2.connect(**Config.DATABASE_CONFIG)