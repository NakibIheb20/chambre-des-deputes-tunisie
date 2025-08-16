import psycopg2


def db_conn():
    conn = psycopg2.connect(
        database="Chambre_des_deputes",
        host="localhost",
        user="postgres",
        password="finix1000",
        port="5432"
    )
    return conn
