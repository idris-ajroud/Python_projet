import hashlib
import json
from pathlib import Path

caracteres_speciaux = "!@#$%^&*"
chemin = Path(__file__).with_name("test.json")

while True:
    mot_de_passe = input("Veuillez entrer votre mot de passe : ")
    erreurs = []

    if len(mot_de_passe) < 8:
        erreurs.append("Il faut au moins 8 caractères.")

    if not any(caractere.isupper() for caractere in mot_de_passe):
        erreurs.append("Il faut au moins une majuscule.")

    if not any(caractere.islower() for caractere in mot_de_passe):
        erreurs.append("Il faut au moins une minuscule.")

    if not any(caractere in "0123456789" for caractere in mot_de_passe):
        erreurs.append("Il faut au moins un chiffre.")

    if not any(caractere in caracteres_speciaux for caractere in mot_de_passe):
        erreurs.append(f"Il faut un caractère spécial parmi {caracteres_speciaux}.")

    if erreurs:
        for erreur in erreurs:
            print("-", erreur)
        continue

    mot_de_passe_hache = hashlib.sha256(mot_de_passe.encode("utf-8")).hexdigest()

    # 1. Lire le fichier s'il existe, sinon partir d'une liste vide.
    historique = []
    if chemin.exists():
        with chemin.open("r", encoding="utf-8") as fichier:
            historique = json.load(fichier)

    # Ton ancien fichier pouvait contenir une seule entrée au lieu d'une liste.
    if isinstance(historique, dict):
        historique = [historique]

    # 2. Ajouter le nouveau hachage à la liste.
    historique.append(mot_de_passe_hache)

    # 3. Enregistrer toute la liste dans le fichier.
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(historique, fichier, indent=4)

    print(f"Hachage ajouté. Total : {len(historique)} enregistrement(s).")