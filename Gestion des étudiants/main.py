matricules_existants = ["E001", "E002"]
matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age_saisi = input("Âge : ")
filiere = input("Filière : ")
age = int(age_saisi)
if age >= 16 and matricule not in matricules_existants:
    # d) Enregistrement avec les variables
    # e) Message de confirmation
    print("Étudiant enregistré avec succès !")
    print("-" * 30)
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom.upper()}")
    print(f"Prénom    : {prenom.capitalize()}")
    print(f"Âge       : {age} ans")
    print(f"Filière   : {filiere}")
    print("-" * 30)
else:
    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    if matricule in matricules_existants:
        print("Erreur : ce matricule existe déjà.") #provisoire,

choix = ""
while choix != "7":
    print("=" * 40)
    print("     GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = input("Votre choix : ")
    if choix == "1":
        print("Ajouter un étudiant (à venir)")
    elif choix == "2":
        print("Afficher les étudiants (à venir)")
    elif choix == "3":
        print("Rechercher un étudiant (à venir)")
    elif choix == "4":
        print("Enregistrer les notes (à venir)")
    elif choix == "5":
        print("Afficher le bulletin (à venir)")
    elif choix == "6":
        print("Afficher les statistiques (à venir)")
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre de 1 à 7.")
        etudiant = {
    "matricule": "ETU001",
    "nom": "DIOP",
    "prenom": "Ali",
    "age": 20,
    "filiere": "GELO"
}
