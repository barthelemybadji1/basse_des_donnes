# etiquette.py
from connexion import obtenir_connexion
from mysql.connector import Error

def lister_etiquettes(id_user):
    """Affiche toutes les etiquettes de l'utilisateur."""
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM ETIQUETTE WHERE id_user = %s",
            (id_user,)
        )
        etiquettes = cursor.fetchall()

        if not etiquettes:
            print("\n[INFO] Vous n'avez aucune etiquette.")
            return []

        print("\n--- MES ETIQUETTES ---")
        print(f"{'ID':<5} {'NOM'}")
        print("-" * 30)
        for e in etiquettes:
            print(f"{e['id_etiquette']:<5} #{e['nom_etiquette']}")

        return etiquettes

    except Error as e:
        print(f"[ERREUR] {e}")
        return []
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def ajouter_etiquette_tache(id_user):
    """Ajoute une etiquette a une tache."""
    print("\n--- AJOUTER UNE ETIQUETTE A UNE TACHE ---")
    id_tache = input("ID de la tache : ").strip()

    etiquettes = lister_etiquettes(id_user)

    print("\n  N. Creer une nouvelle etiquette")
    choix = input("ID etiquette existante ou N pour nouvelle : ").strip().lower()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()

        if choix == "n":
            nom = input("Nom de la nouvelle etiquette : ").strip()
            if not nom:
                print("[ERREUR] Le nom est obligatoire.")
                return
            cursor.execute(
                "INSERT INTO ETIQUETTE (nom_etiquette, id_user) VALUES (%s, %s)",
                (nom, id_user)
            )
            conn.commit()
            id_etiquette = cursor.lastrowid
            print(f"[OK] Etiquette #{nom} creee !")
        else:
            id_etiquette = choix

        cursor.execute(
            "INSERT INTO TACHE_ETIQUETTE (id_tache, id_etiquette) VALUES (%s, %s)",
            (id_tache, id_etiquette)
        )
        conn.commit()
        print("[OK] Etiquette ajoutee a la tache !")

    except Error as e:
        if "Duplicate" in str(e):
            print("[INFO] Cette etiquette est deja associee a cette tache.")
        else:
            print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def retirer_etiquette_tache(id_user):
    """Retire une etiquette d'une tache."""
    print("\n--- RETIRER UNE ETIQUETTE ---")
    id_tache = input("ID de la tache : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT e.id_etiquette, e.nom_etiquette
            FROM ETIQUETTE e
            JOIN TACHE_ETIQUETTE te ON e.id_etiquette = te.id_etiquette
            WHERE te.id_tache = %s AND e.id_user = %s
        """, (id_tache, id_user))
        etiquettes = cursor.fetchall()

        if not etiquettes:
            print("[INFO] Cette tache n'a aucune etiquette.")
            return

        print(f"{'ID':<5} {'NOM'}")
        print("-" * 30)
        for e in etiquettes:
            print(f"{e['id_etiquette']:<5} #{e['nom_etiquette']}")

        id_etiquette = input("ID etiquette a retirer : ").strip()
        cursor.execute(
            "DELETE FROM TACHE_ETIQUETTE WHERE id_tache = %s AND id_etiquette = %s",
            (id_tache, id_etiquette)
        )
        conn.commit()
        print("[OK] Etiquette retiree de la tache !")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def menu_etiquettes(id_user):
    """Menu de gestion des etiquettes."""
    while True:
        print("\n--- GESTION DES ETIQUETTES ---")
        print("  1. Voir mes etiquettes")
        print("  2. Ajouter une etiquette a une tache")
        print("  3. Retirer une etiquette d'une tache")
        print("  0. Retour")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            lister_etiquettes(id_user)
        elif choix == "2":
            ajouter_etiquette_tache(id_user)
        elif choix == "3":
            retirer_etiquette_tache(id_user)
        elif choix == "0":
            break
        else:
            print("[ERREUR] Choix invalide.")