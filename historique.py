# historique.py
from connexion import obtenir_connexion
from mysql.connector import Error

def voir_historique(id_user):
    """Affiche l'historique des changements de statut d'une tache."""
    print("\n--- HISTORIQUE D'UNE TACHE ---")
    id_tache = input("ID de la tache : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)

        # Vérifier que la tache appartient à l'utilisateur
        cursor.execute(
            "SELECT titre FROM TACHE WHERE id_tache = %s AND id_user = %s",
            (id_tache, id_user)
        )
        tache = cursor.fetchone()

        if not tache:
            print("[ERREUR] Tache introuvable.")
            return

        print(f"\nHistorique de : {tache['titre']}")
        print("-" * 60)

        cursor.execute("""
            SELECT ancien_statut, nouveau_statut, date_changement, commentaire
            FROM HISTORIQUE
            WHERE id_tache = %s
            ORDER BY date_changement ASC
        """, (id_tache,))
        historique = cursor.fetchall()

        if not historique:
            print("[INFO] Aucun changement de statut enregistre.")
            return

        print(f"{'DATE':<22} {'AVANT':<12} {'APRES':<12} {'COMMENTAIRE'}")
        print("-" * 60)
        for h in historique:
            date = str(h['date_changement'])
            avant = h['ancien_statut'] or 'N/A'
            apres = h['nouveau_statut']
            commentaire = h['commentaire'] or ''
            print(f"{date:<22} {avant:<12} {apres:<12} {commentaire}")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def voir_statistiques(id_user):
    """Affiche les statistiques personnelles de l'utilisateur."""
    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)

        # Total des taches
        cursor.execute(
            "SELECT COUNT(*) AS total FROM TACHE WHERE id_user = %s",
            (id_user,)
        )
        total = cursor.fetchone()["total"]

        if total == 0:
            print("\n[INFO] Vous n'avez aucune tache.")
            return

        # Par statut
        cursor.execute("""
            SELECT statut, COUNT(*) AS nb
            FROM TACHE WHERE id_user = %s
            GROUP BY statut
        """, (id_user,))
        par_statut = cursor.fetchall()

        # Par priorite
        cursor.execute("""
            SELECT priorite, COUNT(*) AS nb
            FROM TACHE WHERE id_user = %s
            GROUP BY priorite
        """, (id_user,))
        par_priorite = cursor.fetchall()

        # Taux de completion
        cursor.execute("""
            SELECT COUNT(*) AS nb FROM TACHE
            WHERE id_user = %s AND statut = 'terminee'
        """, (id_user,))
        terminees = cursor.fetchone()["nb"]
        taux = round((terminees / total) * 100, 1)

        print("\n--- MES STATISTIQUES ---")
        print(f"  Total des taches : {total}")
        print(f"  Taux de completion : {taux}%")

        print("\n  Par statut :")
        print(f"  {'STATUT':<15} {'NB':<5} {'%'}")
        print("  " + "-" * 30)
        for s in par_statut:
            pct = round((s['nb'] / total) * 100, 1)
            print(f"  {s['statut']:<15} {s['nb']:<5} {pct}%")

        print("\n  Par priorite :")
        print(f"  {'PRIORITE':<15} {'NB':<5} {'%'}")
        print("  " + "-" * 30)
        for p in par_priorite:
            pct = round((p['nb'] / total) * 100, 1)
            print(f"  {p['priorite']:<15} {p['nb']:<5} {pct}%")

    except Error as e:
        print(f"[ERREUR] {e}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()