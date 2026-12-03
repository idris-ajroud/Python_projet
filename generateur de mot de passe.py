import os
import hashlib
import json
import tkinter as tk

# fenêtre
fenetre = tk.Tk()

fenetre.title("Générateur de mots de passe")
fenetre.geometry("600x500")
fenetre.configure(bg="#0F172A")

# titre
titre = tk.Label(
    fenetre,
    text="Générateur de mots de passe",
    font=("Arial", 22, "bold"),
    bg="#0F172A",
    fg="white"
)

titre.pack(pady=30)



# Bouton
bouton = tk.Button(
    fenetre,
    text="Générer un mot de passe",
    font=("Arial", 15, "bold"),
    bg="#5DF59D",
    fg="#0F172A"
)

bouton.pack(pady=20)



#entrez mot de passe

texte = tk.Label(fenetre, text="Écrire votre mot de passe")
texte.pack(pady=10)

entree = tk.Entry(fenetre, font=("Arial", 15), show="*")
entree.pack(pady=10)





#vérification mot de passe

def verifier():

    mdp = entree.get()

    majuscule = any(c.isupper() for c in mdp)
    chiffre = any(c.isdigit() for c in mdp)
    symbole = any(not c.isalnum() and not c.isspace() for c in mdp)

    if len(mdp) < 8:
        resultat.config(text="Minimum 8 caractères", fg="red")

    elif not majuscule:
        resultat.config(text="Il manque une majuscule", fg="red")

    elif not chiffre:
        resultat.config(text="Il manque un chiffre", fg="red")

    elif not symbole:
        resultat.config(text="Il manque un symbole", fg="red")

    else:
        enregistrer(mdp)
        resultat.config(
            text="Mot de passe valide",
            fg="green"
        )

#bouton pour verifier
bouton_verifier = tk.Button(
    fenetre,
    text="Connexion",
    font=("Arial", 15, "bold"),
    command=verifier
)

bouton_verifier.pack(pady=10)

resultat = tk.Label(fenetre, text="")
resultat.pack(pady=10)

#enregistrement mdp

def enregistrer(mdp):

    mdp_hache = hashlib.sha256(mdp.encode()).hexdigest()

    donnees = {
        "mot_de_passe": mdp_hache
    }

    dossier = os.path.dirname(os.path.abspath(__file__))
    chemin = os.path.join(dossier, "passwords.json")

    with open(chemin, "w") as fichier:
        json.dump(donnees, fichier, indent=4)

    print("Mot de passe enregistré ")
    print(chemin)

# Garder la fenêtre ouverte

fenetre.mainloop()



