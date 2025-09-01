import tkinter as tk

class Calculatrice(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculatrice")
        self.resizable(False, False)
        self.exp = tk.StringVar(value="")  # expression en cours

        # Affichage
        entry = tk.Entry(self, textvariable=self.exp, font=("Segoe UI", 22), bd=8,
                         relief="ridge", justify="right")
        entry.grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=10, padx=6, pady=6)
        entry.focus_set()

        # Boutons (affichage, valeur envoyée à l'expression)
        boutons = [
            [("C", "C"), ("⌫", "BS"), ("÷", "/"), ("×", "*")],
            [("7", "7"), ("8", "8"), ("9", "9"), ("−", "-")],
            [("4", "4"), ("5", "5"), ("6", "6"), ("+", "+")],
            [("1", "1"), ("2", "2"), ("3", "3"), ("=", "=")],
            [("0", "0"), (".", "."), ("(", "("), (")", ")")],
        ]

        for r, ligne in enumerate(boutons, start=1):
            for c, (label, val) in enumerate(ligne):
                cmd = (self.calculer if val == "="
                       else self.effacer if val == "C"
                       else self.retour if val == "BS"
                       else lambda v=val: self.ajouter(v))
                b = tk.Button(self, text=label, command=cmd, font=("Segoe UI", 16),
                              width=4, height=2)
                b.grid(row=r, column=c, padx=4, pady=4, sticky="nsew")

        # Mise en page responsive
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
        for i in range(1, 6):
            self.grid_rowconfigure(i, weight=1)

        # Raccourcis clavier
        for ch in "0123456789.+-*/()":
            self.bind(ch, self._on_key)
        self.bind("<Return>", lambda e: self.calculer())
        self.bind("<KP_Enter>", lambda e: self.calculer())
        self.bind("<BackSpace>", lambda e: self.retour())
        self.bind("<Escape>", lambda e: self.effacer())

    def _on_key(self, event):
        self.ajouter(event.char)

    def ajouter(self, texte: str):
        self.exp.set(self.exp.get() + texte)

    def effacer(self):
        self.exp.set("")

    def retour(self):
        self.exp.set(self.exp.get()[:-1])

    def calculer(self):
        expr = self.exp.get().replace("÷", "/").replace("×", "*").replace("−", "-")
        try:
            # Évalue l'expression de manière restreinte
            # (pas de variables ni de fonctions utilisateur)
            resultat = eval(expr, {"__builtins__": {}}, {})
            self.exp.set(str(resultat))
        except Exception:
            self.exp.set("Erreur")

if __name__ == "__main__":
    Calculatrice().mainloop()
