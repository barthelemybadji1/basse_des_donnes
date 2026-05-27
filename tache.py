# tache.py
from connexion import obtenir_connexion
from mysql.connector import Error

def ajouter_tache(id_user):
    """Ajoute une nouvelle tache."""
    print("\n--- AJOUTER UNE TACHE ---")
    titre = input("Titre (obligatoire) : ").strip()
    if not titre:
        print("[ERREUR] Le titre est obligatoire.")
        return

    description  = input("Description (optionnelle) : ").strip()
    date_echeance = input("Date echeance (AAAA-MM-JJ) ou laisser vide : ").strip()
    print("Priorite : 1-basse  2-normale  3-haute  4-urgente")
    choix_priorite = input("Votre choix (defaut: normale) : ").strip()

    priorites = {"1": "basse", "2": "normale", "3": "haute", "4": "urgente"}
    priorite = priorites.get(choix_priorite, "normale")

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = """INSERT INTO TACHE (titre, description, date_echeance, priorite, id_user)
                 VALUES (%s, %s, %s, %s, %s)"""
        valeurs = (
            titre,
            description or None,
            date_echeance or None,
            priorite,
            id_user
        )
        cursor.execute(sql, valeurs)
        conn.commit()
        print("[OK] Tache ajoutee avec succes !")
    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def lister_taches(id_user):
    """Affiche toutes les taches de l'utilisateur."""
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT t.id_tache, t.titre, t.statut, t.priorite,
                        t.date_echeance, c.nom_categorie
                 FROM TACHE t
                 LEFT JOIN CATEGORIE c ON t.id_categorie = c.id_categorie
                 WHERE t.id_user = %s
                 ORDER BY FIELD(t.priorite,'urgente','haute','normale','basse'),
                          t.date_echeance ASC"""
        cursor.execute(sql, (id_user,))
        taches = cursor.fetchall()

        if not taches:
            print("\n[INFO] Vous n'avez aucune tache pour le moment.")
            return

        print("\n--- MES TACHES ---")
        print(f"{'ID':<5} {'TITRE':<30} {'STATUT':<12} {'PRIORITE':<10} {'ECHEANCE':<12} {'CATEGORIE'}")
        print("-" * 80)
        for t in taches:
            print(f"{t['id_tache']:<5} {t['titre']:<30} {t['statut']:<12} {t['priorite']:<10} {str(t['date_echeance'] or 'N/A'):<12} {t['nom_categorie'] or 'Aucune'}")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def modifier_tache(id_user):
    """Modifie une tache existante."""
    lister_taches(id_user)
    id_tache = input("\nID de la tache a modifier : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM TACHE WHERE id_tache = %s AND id_user = %s", (id_tache, id_user))
        tache = cursor.fetchone()

        if not tache:
            print("[ERREUR] Tache introuvable.")
            return

        print(f"\nTitre actuel      : {tache['titre']}")
        print(f"Description       : {tache['description'] or 'Aucune'}")
        print(f"Date echeance     : {tache['date_echeance'] or 'Non definie'}")
        print(f"Priorite actuelle : {tache['priorite']}")
        print("(Laissez vide pour ne pas modifier)")

        nouveau_titre      = input("Nouveau titre : ").strip()
        nouvelle_desc      = input("Nouvelle description : ").strip()
        nouvelle_echeance  = input("Nouvelle echeance (AAAA-MM-JJ) : ").strip()
        print("Priorite : 1-basse  2-normale  3-haute  4-urgente")
        choix = input("Nouvelle priorite : ").strip()
        priorites = {"1": "basse", "2": "normale", "3": "haute", "4": "urgente"}

        titre     = nouveau_titre     or tache["titre"]
        desc      = nouvelle_desc     or tache["description"]
        echeance  = nouvelle_echeance or tache["date_echeance"]
        priorite  = priorites.get(choix, tache["priorite"])

        cursor.execute("""UPDATE TACHE SET titre=%s, description=%s,
                          date_echeance=%s, priorite=%s
                          WHERE id_tache=%s AND id_user=%s""",
                       (titre, desc, echeance, priorite, id_tache, id_user))
        conn.commit()
        print("[OK] Tache modifiee avec succes !")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def changer_statut(id_user):
    """Change le statut d'une tache et enregistre dans l'historique."""
    lister_taches(id_user)
    id_tache = input("\nID de la tache : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM TACHE WHERE id_tache = %s AND id_user = %s", (id_tache, id_user))
        tache = cursor.fetchone()

        if not tache:
            print("[ERREUR] Tache introuvable.")
            return

        print(f"\nStatut actuel : {tache['statut']}")
        print("1-a_faire  2-en_cours  3-terminee  4-annulee")
        choix = input("Nouveau statut : ").strip()
        statuts = {"1": "a_faire", "2": "en_cours", "3": "terminee", "4": "annulee"}
        nouveau_statut = statuts.get(choix)

        if not nouveau_statut:
            print("[ERREUR] Choix invalide.")
            return

        commentaire = input("Commentaire (optionnel) : ").strip()

        cursor.execute("UPDATE TACHE SET statut=%s WHERE id_tache=%s", (nouveau_statut, id_tache))
        cursor.execute("""INSERT INTO HISTORIQUE (id_tache, ancien_statut, nouveau_statut, commentaire)
                          VALUES (%s, %s, %s, %s)""",
                       (id_tache, tache["statut"], nouveau_statut, commentaire or None))
        conn.commit()
        print("[OK] Statut mis a jour !")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def supprimer_tache(id_user):
    """Supprime une tache apres confirmation."""
    lister_taches(id_user)
    id_tache = input("\nID de la tache a supprimer : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT titre FROM TACHE WHERE id_tache = %s AND id_user = %s", (id_tache, id_user))
        tache = cursor.fetchone()

        if not tache:
            print("[ERREUR] Tache introuvable.")
            return

        confirmation = input(f"Supprimer '{tache['titre']}' ? (o/n) : ").strip().lower()
        if confirmation != "o":
            print("[INFO] Suppression annulee.")
            return

        cursor.execute("DELETE FROM TACHE WHERE id_tache = %s AND id_user = %s", (id_tache, id_user))
        conn.commit()
        print("[OK] Tache supprimee !")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()