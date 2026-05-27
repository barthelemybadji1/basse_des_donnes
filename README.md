\# TaskFlow - Gestionnaire de Taches Personnel



Application en console Python connectee a une base de donnees MySQL.



\## Auteur

Barthelemy BADJI - Licence Informatique - Groupe ISI



\## Technologies utilisees

\- Python 3.x

\- MySQL / MariaDB

\- mysql-connector-python



\## Prerequis

\- Python 3.8 ou superieur

\- MySQL / MariaDB installe et demarre

\- pip install mysql-connector-python



\## Installation et lancement

1\. Cloner le depot

2\. Creer la base de donnees en executant les scripts SQL

3\. Adapter les parametres de connexion dans connexion.py

4\. Lancer l'application : python main.py



\## Fonctionnalites implementees

\- \[x] Connexion MySQL

\- \[x] Inscription et connexion utilisateur

\- \[x] Ajout, affichage, modification, suppression de taches

\- \[x] Changement de statut avec historique

\- \[x] Filtres et recherche

\- \[x] Gestion des categories

\- \[x] Gestion des etiquettes

\- \[x] Historique et statistiques



\## Structure du projet

taskflow/

+-- main.py

+-- connexion.py

+-- utilisateur.py

+-- tache.py

+-- categorie.py

+-- etiquette.py

+-- historique.py

+-- affichage.py

+-- README.md

