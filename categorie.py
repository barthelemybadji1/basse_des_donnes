# categorie.py
from connexion import obtenir_connexion
from mysql.connector import Error

def creer_categorie(id_user):
    """Crée une nouvelle catégorie."""
    print("\n--- CREER UNE CATEGORIE ---")
    nom = input("Nom de la categorie : ").strip()
    if not nom:
        print("[ERREUR] Le nom est obligatoire.")
        return

    print("Couleur : 1-rouge  2-vert  3-bleu  4-jaune  5-blanc")
    choix = input("Votre choix (defaut: blanc) : ").strip()
    couleurs = {"1": "rouge", "2": "vert", "3": "bleu", "4": "jaune", "5": "blanc"}
    couleur = couleurs.get(choix, "blanc")

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO CATEGORIE (nom_categorie, couleur, id_user) VALUES (%s, %s, %s)",
            (nom, couleur, id_user)
        )
        conn.commit()
        print("[OK] Categorie creee avec succes !")
    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def lister_categories(id_user):
    """Affiche toutes les categories avec le nombre de taches."""
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT c.id_categorie, c.nom_categorie, c.couleur,
                        COUNT(t.id_tache) AS nb_taches
                 FROM CATEGORIE c
                 LEFT JOIN TACHE t ON c.id_categorie = t.id_categorie
                 WHERE c.id_user = %s
                 GROUP BY c.id_categorie"""
        cursor.execute(sql, (id_user,))
        categories = cursor.fetchall()

        if not categories:
            print("\n[INFO] Vous n'avez aucune categorie.")
            return []

        print("\n--- MES CATEGORIES ---")
        print(f"{'ID':<5} {'NOM':<25} {'COULEUR':<10} {'TACHES'}")
        print("-" * 50)
        for c in categories:
            print(f"{c['id_categorie']:<5} {c['nom_categorie']:<25} {c['couleur']:<10} {c['nb_taches']}")

        return categories

    except Error as e:
        print(f"[ERREUR] {e}")
        return []
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def supprimer_categorie(id_user):
    """Supprime une categorie apres confirmation."""
    categories = lister_categories(id_user)
    if not categories:
        return

    id_cat = input("\nID de la categorie a supprimer : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT nom_categorie FROM CATEGORIE WHERE id_categorie = %s AND id_user = %s",
            (id_cat, id_user)
        )
        cat = cursor.fetchone()

        if not cat:
            print("[ERREUR] Categorie introuvable.")
            return

        confirmation = input(f"Supprimer '{cat['nom_categorie']}' ? (o/n) : ").strip().lower()
        if confirmation != "o":
            print("[INFO] Suppression annulee.")
            return

        cursor.execute(
            "DELETE FROM CATEGORIE WHERE id_categorie = %s AND id_user = %s",
            (id_cat, id_user)
        )
        conn.commit()
        print("[OK] Categorie supprimee ! Les taches associees restent sans categorie.")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def menu_categories(id_user):
    """Menu de gestion des categories."""
    while True:
        print("\n--- GESTION DES CATEGORIES ---")
        print("  1. Voir mes categories")
        print("  2. Creer une categorie")
        print("  3. Supprimer une categorie")
        print("  0. Retour")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            lister_categories(id_user)
        elif choix == "2":
            creer_categorie(id_user)
        elif choix == "3":
            supprimer_categorie(id_user)
        elif choix == "0":
            break
        else:
            print("[ERREUR] Choix invalide.")