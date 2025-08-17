import tkinter as tk

# Fonction pour ajouter un caractère au champ d'entrée
def ajouter_au_champ(caractere):
    champ_calcul.insert(tk.END, caractere)

# Fonction pour évaluer l'expression et afficher le résultat
def evaluer():
    try:
        resultat = eval(champ_calcul.get())
        champ_calcul.delete(0, tk.END)
        champ_calcul.insert(tk.END, str(resultat))
    except Exception:
        champ_calcul.delete(0, tk.END)
        champ_calcul.insert(tk.END, "Erreur")

# Fonction pour effacer le champ d'entrée
def effacer():
    champ_calcul.delete(0, tk.END)

# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("Calculatrice")

# Champ de saisie pour afficher l'expression et le résultat
champ_calcul = tk.Entry(fenetre, font=("Arial", 16), width=15, borderwidth=5, justify="right")
champ_calcul.grid(row=0, column=0, columnspan=4)

# Création des boutons numériques et opérateurs
boutons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

# Positionnement des boutons dans une grille
ligne = 1
colonne = 0
for bouton in boutons:
    if bouton == "=":
        tk.Button(fenetre, text=bouton, width=10, height=3, command=evaluer).grid(row=ligne, column=colonne, columnspan=2)
    else:
        tk.Button(fenetre, text=bouton, width=5, height=3, command=lambda x=bouton: ajouter_au_champ(x)).grid(row=ligne, column=colonne)
    colonne += 1
    if colonne > 3:
        colonne = 0
        ligne += 1

# Bouton pour effacer l'entrée
tk.Button(fenetre, text="C", width=5, height=3, command=effacer).grid(row=ligne, column=0)

# Lancer l'application
fenetre.mainloop()