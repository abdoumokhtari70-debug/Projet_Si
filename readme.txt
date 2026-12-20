Projet_Si — Système de gestion des résidences étudiantes à Londres

Cours : Systèmes d'information 2 (USTHB - R. BOUDOUR)

Date limite de remise : Mardi 19 janvier 2027

Coordinateur : Abderrahman Mokhtari

Équipe : Abderrahman Mokhtari,  amdjed khelif ,  yazid aimene 


Structure du projet :
- config/ : configuration générale (settings.py, urls.py)
- templates/base.html : modèle commun (Bootstrap CDN)
- residences/ : Residence, Chambre
- candidatures/ : Etudiant, Candidature
- paiements/ : Paiement
- maintenance/ : DemandeMaintenance
- tableau_de_bord/ : statistiques et reporting


Installation et exécution locale :
1. Ouvrir un terminal dans le dossier Projet_Si.
2. Vérifier l'environnement : python manage.py check
3. Appliquer les migrations : python manage.py migrate
4. Lancer le serveur : python manage.py runserver
5. Accéder à l'administration : http://127.0.0.1:8000/admin/

Compte de test (local) :
- Utilisateur : ABDOUMOKH (créé via createsuperuser ; mot de passe non stocké ici)

Scénario de test rapide :
- Créer des données via /admin/ (résidence, chambre, étudiant, candidature, paiement, maintenance) puis tester les vues intégrées.

Répartition des tâches :
- Voir le tableau détaillé ("qui a fait quoi") dans le rapport LaTeX.