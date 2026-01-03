import string
import tkinter as tk
from tkinter import scrolledtext

# =========================
#  Déchiffrement César
# =========================
def cesar_dechiffrement(texte, cle):
    resultat = ""
    for c in texte:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultat += chr((ord(c) - base - cle) % 26 + base)
        else:
            resultat += c
    return resultat


# =========================
#  Évaluation linguistique
# =========================
mots_frequents = [
    "le", "la", "les", "de", "des", "un", "une",
    "et", "est", "pour", "que", "qui", "dans"
]

frequence_fr = {
    'e': 0.14, 'a': 0.08, 's': 0.08, 't': 0.07,
    'i': 0.07, 'n': 0.07, 'r': 0.06, 'u': 0.06,
    'l': 0.05, 'o': 0.05
}

def score_linguistique(texte):
    texte_min = texte.lower()
    score = 0

    # Présence de mots français
    for mot in mots_frequents:
        if mot in texte_min:
            score += 2

    # Fréquence des lettres
    total = len(texte_min)
    if total == 0:
        return 0

    for lettre, freq in frequence_fr.items():
        score += (texte_min.count(lettre) / total) * freq * 10

    # Pénalité caractères non cohérents
    for c in texte:
        if c not in string.ascii_letters + " '":
            score -= 0.5

    return score


# =========================
#  Cryptanalyse automatique
# =========================
def cryptanalyse_cesar(texte_chiffre):
    resultats = []

    for cle in range(26):
        texte_clair = cesar_dechiffrement(texte_chiffre, cle)
        score = score_linguistique(texte_clair)

        resultats.append({
            "cle": cle,
            "texte": texte_clair,
            "score": score
        })

    resultats.sort(key=lambda x: x["score"], reverse=True)
    return resultats


# =========================
#  Interface graphique
# =========================
def analyser():
    texte = entree.get("1.0", tk.END).strip()
    if not texte:
        return

    resultats = cryptanalyse_cesar(texte)
    meilleur = resultats[0]

    sortie.config(state="normal")
    sortie.delete("1.0", tk.END)

    sortie.insert(tk.END, "🔐 Chiffrement probable : César\n")
    sortie.insert(tk.END, f"🔑 Clé probable : {meilleur['cle']}\n")
    sortie.insert(tk.END, f"📊 Score : {round(meilleur['score'], 2)}\n\n")
    sortie.insert(tk.END, "📜 Texte clair proposé :\n")
    sortie.insert(tk.END, meilleur["texte"])

    sortie.insert(tk.END, "\n\n--- Autres hypothèses (Top 3) ---\n")
    for r in resultats[1:4]:
        sortie.insert(
            tk.END,
            f"Clé {r['cle']} | Score {round(r['score'],2)} | {r['texte']}\n"
        )

    sortie.config(state="disabled")


# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Cryptanalyse intelligente – Chiffrement de César")
fenetre.geometry("650x450")

tk.Label(
    fenetre,
    text="Texte chiffré :",
    font=("Arial", 10, "bold")
).pack(anchor="w", padx=10, pady=(10, 0))

entree = scrolledtext.ScrolledText(fenetre, height=6)
entree.pack(fill="x", padx=10)

tk.Button(
    fenetre,
    text="Analyser",
    command=analyser,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold")
).pack(pady=10)

tk.Label(
    fenetre,
    text="Résultat de la cryptanalyse :",
    font=("Arial", 10, "bold")
).pack(anchor="w", padx=10)

sortie = scrolledtext.ScrolledText(fenetre, height=10, state="disabled")
sortie.pack(fill="both", expand=True, padx=10, pady=(0, 10))

fenetre.mainloop()
