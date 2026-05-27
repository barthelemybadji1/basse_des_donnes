# utilisateur.py
import hashlib
from connexion import obtenir_connexion
from mysql.connector import Error

def hasher_mdp(mot_de_passe):
    """Transforme le mot de passe en code secret (hash SHA-256)."""
    return hashlib.sha256(mot_de_passe.encode()).hexdigest()

def inscrire_utilisateur():
    """Crée un nouveau compte utilisateur."""
    print("\n--- INSCRIPTION ---")
    nom = input("Nom d'utilisateur : ").strip()
    email = input("Email : ").strip()
    mdp = input("Mot de passe : ").strip()
    mdp2 = input("Confirmez le mot de passe : ").strip()

    if mdp != mdp2:
        print("[ERREUR] Les mots de passe ne correspondent pas.")
        return False

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor()
        sql = "INSERT INTO UTILISATEUR (nom_utilisateur, email, mot_de_passe) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nom, email, hasher_mdp(mdp)))
        conn.commit()
        print("[OK] Inscription réussie ! Vous pouvez vous connecter.")
        return True
    except Error as e:
        if "Duplicate" in str(e):
            print("[ERREUR] Ce nom d'utilisateur ou email existe déjà.")
        else:
            print(f"[ERREUR] {e}")
        return False
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

def connecter_utilisateur():
    """Connecte un utilisateur et retourne ses infos de session."""
    print("\n--- CONNEXION ---")
    nom = input("Nom d'utilisateur : ").strip()
    mdp = input("Mot de passe : ").strip()

    conn = None
    cursor = None
    try:
        conn = obtenir_connexion()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM UTILISATEUR WHERE nom_utilisateur = %s"
        cursor.execute(sql, (nom,))
        utilisateur = cursor.fetchone()

        if utilisateur is None:
            print("[ERREUR] Nom d'utilisateur introuvable.")
            return None

        if utilisateur["mot_de_passe"] != hasher_mdp(mdp):
            print("[ERREUR] Mot de passe incorrect.")
            return None

        print(f"[OK] Bienvenue, {utilisateur['nom_utilisateur']} !")
        return utilisateur

    except Error as e:
        print(f"[ERREUR] {e}")
        return None
    finally:
        if cursor: cursor.close()
        if conn: conn.close()