# main.py
from affichage import afficher_menu_accueil, afficher_menu_principal
from utilisateur import inscrire_utilisateur, connecter_utilisateur
from tache import ajouter_tache, lister_taches, modifier_tache, changer_statut, supprimer_tache
from categorie import menu_categories
from etiquette import menu_etiquettes
from historique import voir_historique, voir_statistiques
from connexion import obtenir_connexion
from mysql.connector import Error

def afficher_resultats(taches):
    if not taches:
        print("\n[INFO] Aucune tache trouvee.")
        return
    print(f"\n{'ID':<5} {'TITRE':<30} {'STATUT':<12} {'PRIORITE':<10} {'ECHEANCE'}")
    print("-" * 70)
    for t in taches:
        print(f"{t['id_tache']:<5} {t['titre']:<30} {t['statut']:<12} {t['priorite']:<10} {str(t.get('date_echeance') or 'N/A')}")

def menu_recherche(id_user):
    while True:
        print("\n--- RECHERCHE ---")
        print("  1. Filtrer par statut")
        print("  2. Filtrer par priorite")
        print("  3. Recherche par mot-cle")
        print("  4. Taches en retard")
        print("  5. Taches du jour")
        print("  0. Retour")
        choix = input("Votre choix : ").strip()

        conn = None
        cursor = None
        try:
            conn = obtenir_connexion()
            cursor = conn.cursor(dictionary=True)

            if choix == "1":
                print("1-a_faire  2-en_cours  3-terminee  4-annulee")
                c = input("Statut : ").strip()
                statuts = {"1":"a_faire","2":"en_cours","3":"terminee","4":"annulee"}
                statut = statuts.get(c)
                if statut:
                    cursor.execute("SELECT * FROM TACHE WHERE id_user=%s AND statut=%s", (id_user, statut))
                    afficher_resultats(cursor.fetchall())
            elif choix == "2":
                print("1-basse  2-normale  3-haute  4-urgente")
                c = input("Priorite : ").strip()
                priorites = {"1":"basse","2":"normale","3":"haute","4":"urgente"}
                priorite = priorites.get(c)
                if priorite:
                    cursor.execute("SELECT * FROM TACHE WHERE id_user=%s AND priorite=%s", (id_user, priorite))
                    afficher_resultats(cursor.fetchall())
            elif choix == "3":
                mot = input("Mot-cle : ").strip()
                valeur = f"%{mot}%"
                cursor.execute("SELECT * FROM TACHE WHERE id_user=%s AND (titre LIKE %s OR description LIKE %s)", (id_user, valeur, valeur))
                afficher_resultats(cursor.fetchall())
            elif choix == "4":
                cursor.execute("SELECT * FROM TACHE WHERE id_user=%s AND date_echeance < CURDATE() AND statut NOT IN ('terminee','annulee')", (id_user,))
                resultats = cursor.fetchall()
                if resultats:
                    afficher_resultats(resultats)
                else:
                    print("\n[OK] Aucune tache en retard !")
            elif choix == "5":
                cursor.execute("SELECT * FROM TACHE WHERE id_user=%s AND date_echeance = CURDATE()", (id_user,))
                resultats = cursor.fetchall()
                if resultats:
                    afficher_resultats(resultats)
                else:
                    print("\n[INFO] Aucune tache pour aujourd'hui.")
            elif choix == "0":
                break
            else:
                print("[ERREUR] Choix invalide.")
        except Error as e:
            print(f"[ERREUR] {e}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

def main():
    session = None
    while True:
        if session is None:
            print("\n" + "=" * 50)
            print("   TASKFLOW — Gestionnaire de taches")
            print("=" * 50)
            print("  1. Se connecter")
            print("  2. S'inscrire")
            print("  0. Quitter")
            print("=" * 50)
            choix = input("Votre choix : ").strip()

            if choix == "1":
                session = connecter_utilisateur()
            elif choix == "2":
                inscrire_utilisateur()
            elif choix == "0":
                print("\nAu revoir !")
                break
            else:
                print("[ERREUR] Choix invalide.")
        else:
            print("\n" + "=" * 50)
            print(f"  TASKFLOW — Bienvenue, {session['nom_utilisateur']}")
            print("=" * 50)
            print("  1. Voir toutes mes taches")
            print("  2. Ajouter une tache")
            print("  3. Modifier une tache")
            print("  4. Changer le statut d'une tache")
            print("  5. Supprimer une tache")
            print("  6. Gerer mes categories")
            print("  7. Gerer mes etiquettes")
            print("  8. Historique d'une tache")
            print("  9. Rechercher des taches")
            print("  0. Se deconnecter")
            print("=" * 50)
            choix = input("Votre choix : ").strip()

            if choix == "1":
                lister_taches(session["id_user"])
            elif choix == "2":
                ajouter_tache(session["id_user"])
            elif choix == "3":
                modifier_tache(session["id_user"])
            elif choix == "4":
                changer_statut(session["id_user"])
            elif choix == "5":
                supprimer_tache(session["id_user"])
            elif choix == "6":
                menu_categories(session["id_user"])
            elif choix == "7":
                menu_etiquettes(session["id_user"])
            elif choix == "8":
                voir_historique(session["id_user"])
            elif choix == "9":
                menu_recherche(session["id_user"])
            elif choix == "0":
                print(f"\nAu revoir, {session['nom_utilisateur']} !")
                session = None
            else:
                print("[ERREUR] Choix invalide.")

if __name__ == "__main__":
    main()