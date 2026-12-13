matricules_existants = ["E001", "E002"]
matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age_saisi = input("Âge : ")
filiere = input("Filière : ")
age = int(age_saisi)
if age >= 16 and matricule not in matricules_existants:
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
}def creer_etudiant(matricule, nom, prenom, age, filiere):
    """Crée et retourne le dictionnaire d'un étudiant."""
    return {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
FILIERES = ("GELO", "SRT", "DevWeb")
def afficher_filieres():
    print("Filières disponibles :")
    for f in FILIERES:
        print("-", f)
    print("Nombre de filières :", len(FILIERES))
def filiere_valide(filiere):
    return filiere in FILIERES
def ajouter_etudiants():
    nombre = int(input("Combien d'étudiants voulez-vous ajouter ? "))
    for i in range(nombre):
        print(f"\n--- Étudiant {i + 1} ---")
        matricule = input("Matricule : ").strip().upper()
        if rechercher_par_matricule(matricule) is not None:
            print("Ce matricule existe déjà, étudiant ignoré.")
            continue
        nom = input("Nom : ").strip().upper()
        prenom = input("Prénom : ").strip().capitalize()
        age = int(input("Âge : "))
        filiere = input(f"Filière {FILIERES} : ").strip()
        while not filiere_valide(filiere):
            print("Filière invalide.")
            filiere = input(f"Filière {FILIERES} : ").strip()
        etudiants.append(creer_etudiant(matricule, nom, prenom, age, filiere))
        print("Étudiant ajouté.")
def afficher_etudiants():
    if len(etudiants) == 0:
        print("Aucun étudiant dans la liste.")
        return
    for i, e in enumerate(etudiants):
        print(f"[{i}] {e['matricule']} | {e['nom']} {e['prenom']} | "
              f"{e['age']} ans | {e['filiere']}")
def nombre_etudiants():
    print("Nombre total d'étudiants :", len(etudiants))
def rechercher_par_matricule(matricule):
    for e in etudiants:
        if e["matricule"] == matricule:
            return e
    return None
def afficher_par_indice(indice):
    if 0 <= indice < len(etudiants):
        e = etudiants[indice]
        print("Matricule :", e["matricule"])
        print("Nom       :", e["nom"])
        print("Prénom    :", e["prenom"])
        print("Âge       :", e["age"])
        print("Filière   :", e["filiere"])
    else:
        print("Indice invalide.")
def etudiant_existe(matricule):
    return rechercher_par_matricule(matricule) is not None
def trier_etudiants(critere):
    criteres_valides = ("matricule", "nom", "prenom", "age", "filiere")
    if critere not in criteres_valides:
        print("Critère invalide. Choix possibles :", criteres_valides)
        return
    etudiants.sort(key=lambda e: e[critere])
    print(f"Liste triée par {critere}.")
def menu():
    while True:
        print("\n===== GESTION DES ÉTUDIANTS =====")
        print("1. Afficher les filières")
        print("2. Ajouter des étudiants")
        print("3. Afficher la liste des étudiants")
        print("4. Nombre total d'étudiants")
        print("5. Rechercher par matricule")
        print("6. Afficher un étudiant par indice")
        print("7. Vérifier si un étudiant existe")
        print("8. Trier les étudiants")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_filieres()
        elif choix == "2":
            ajouter_etudiants()
        elif choix == "3":
            afficher_etudiants()
        elif choix == "4":
            nombre_etudiants()
        elif choix == "5":
            e = rechercher_par_matricule(input("Matricule : ").strip().upper())
            print(e if e else "Étudiant introuvable.")
        elif choix == "6":
            afficher_par_indice(int(input("Indice : ")))
        elif choix == "7":
            m = input("Matricule : ").strip().upper()
            print("Existe." if etudiant_existe(m) else "N'existe pas.")
        elif choix == "8":
            trier_etudiants(input("Critère (matricule/nom/prenom/age/filiere) : ").strip())
            afficher_etudiants()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
if __name__ == "__main__":
    menu()

