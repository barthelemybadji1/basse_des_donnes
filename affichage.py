# affichage.py
import os

# Couleurs
ROUGE   = "\033[91m"
VERT    = "\033[92m"
JAUNE   = "\033[93m"
BLEU    = "\033[94m"
MAGENTA = "\033[95m"
CYAN    = "\033[96m"
BLANC   = "\033[97m"
RESET   = "\033[0m"
GRAS    = "\033[1m"

def afficher_succes(message):
    print(f"{VERT}{GRAS}[OK]{RESET} {message}")

def afficher_erreur(message):
    print(f"{ROUGE}{GRAS}[ERREUR]{RESET} {message}")

def afficher_info(message):
    print(f"{CYAN}[INFO]{RESET} {message}")
def vider_ecran():
    pass

def afficher_menu_accueil():
    vider_ecran()
    print("=" * 50)
    print(f"{BLEU}{GRAS}   TASKFLOW — Gestionnaire de taches{RESET}")
    print("=" * 50)
    print(f"  {GRAS}1.{RESET} Se connecter")
    print(f"  {GRAS}2.{RESET} S'inscrire")
    print(f"  {GRAS}0.{RESET} {ROUGE}Quitter{RESET}")
    print("=" * 50)

def afficher_menu_principal(nom_utilisateur):
    vider_ecran()
    print("=" * 50)
    print(f"{BLEU}{GRAS}  TASKFLOW — Bienvenue, {nom_utilisateur}{RESET}")
    print("=" * 50)
    print(f"  {GRAS}1.{RESET} Voir toutes mes taches")
    print(f"  {GRAS}2.{RESET} Ajouter une tache")
    print(f"  {GRAS}3.{RESET} Modifier une tache")
    print(f"  {GRAS}4.{RESET} Changer le statut d'une tache")
    print(f"  {GRAS}5.{RESET} Supprimer une tache")
    print(f"  {GRAS}6.{RESET} Gerer mes categories")
    print(f"  {GRAS}7.{RESET} Gerer mes etiquettes")
    print(f"  {GRAS}8.{RESET} Historique d'une tache")
    print(f"  {GRAS}9.{RESET} Rechercher des taches")
    print(f"  {GRAS}0.{RESET} {ROUGE}Se deconnecter{RESET}")
    print("=" * 50)

def afficher_tache(tache):
    couleurs_priorite = {
        "basse"   : BLEU,
        "normale" : BLANC,
        "haute"   : JAUNE,
        "urgente" : ROUGE
    }
    symboles_statut = {
        "a_faire"  : "[ ]",
        "en_cours" : "[~]",
        "terminee" : "[X]",
        "annulee"  : "[-]"
    }
    couleur = couleurs_priorite.get(tache["priorite"], BLANC)
    symbole = symboles_statut.get(tache["statut"], "[ ]")

    print(f"\n  {symbole} {couleur}{GRAS}{tache['titre']}{RESET}")
    print(f"     Priorite  : {couleur}{tache['priorite']}{RESET}")
    print(f"     Statut    : {tache['statut']}")
    print(f"     Echeance  : {tache.get('date_echeance', 'Non definie')}")
    print(f"     Categorie : {tache.get('nom_categorie', 'Aucune')}")
    if tache.get("description"):
        print(f"     Detail    : {tache['description']}")
    print()