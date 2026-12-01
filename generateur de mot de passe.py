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


# Garder la fenêtre ouverte
fenetre.mainloop()