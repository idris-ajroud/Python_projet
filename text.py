import hashlib
mdp = input("entrez")

if len(mdp) < 8 :
    print("le mot de passe n'est pas valide")
else:
    s = hashlib.sha256(mdp.encode()).hexdigest()

    print(s)
