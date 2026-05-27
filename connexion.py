import mysql.connector
from mysql.connector import Error

CONFIG = {
    "host"     : "localhost",
    "user"     : "root",
    "password" : "",
    "database" : "taskflow_db",
    "charset"  : "utf8mb4"
}

def obtenir_connexion():
    try:
        conn = mysql.connector.connect(**CONFIG)
        return conn
    except Error as e:
        print(f"[ERREUR] Impossible de se connecter : {e}")
        return None

def fermer_connexion(conn):
    if conn is not None:
        conn.close()

if __name__ == "__main__":
    conn = obtenir_connexion()
    if conn:
        print("Connexion réussie a taskflow_db !")
    else:
        print("Echec de la connexion.")