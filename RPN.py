class CalculDruideError(Exception):
    """Erreur générale pour le calcul druide."""
    pass


class LecteurFichier:
    """Service chargé de lire un fichier contenant une expression RPN."""

    def __init__(self, chemin):
        self.chemin = chemin

    def lire(self):
        """Retourne le contenu du fichier sous forme de chaîne."""
        try:
            with open(self.chemin, "r") as f:
                contenu = f.read().strip()
                if not contenu:
                    raise CalculDruideError("Le fichier est vide.")
                return contenu
        except FileNotFoundError:
            raise CalculDruideError(f"Fichier introuvable : {self.chemin}")


class ParseurExpression:
    """Service chargé de découper et valider une expression RPN."""

    OPERATEURS = {"+", "-", "*", "/"}

    def parser(self, texte):
        """
        Découpe la chaîne en tokens (nombres ou opérateurs).
        Retourne une liste valide de tokens.
        """
        tokens = texte.split()
        if not tokens:
            raise CalculDruideError("Expression vide.")

        for t in tokens:
            if not (t.isdigit() or t in self.OPERATEURS):
                raise CalculDruideError(f"Symbole invalide détecté : {t}")

        return tokens


class CalculatriceRPN:
    """Service qui effectue le calcul RPN via une pile."""

    def __init__(self):
        self.pile = []

    def _verifier_operandes(self):
        if len(self.pile) < 2:
            raise CalculDruideError("Opérateur avec nombre insuffisant d'opérandes.")

    def _operation(self, op, a, b):
        if op == "+":
            return a + b
        if op == "-":
            return a - b
        if op == "*":
            return a * b
        if op == "/":
            if b == 0:
                raise CalculDruideError("Division par zéro.")
            return a // b  # Division entière pour rester cohérent

    def evaluer(self, tokens):
        """Évalue l'expression RPN donnée en liste de tokens."""
        self.pile = []

        for token in tokens:
            if token.isdigit():
                self.pile.append(int(token))
            else:
                self._verifier_operandes()
                b = self.pile.pop()
                a = self.pile.pop()
                result = self._operation(token, a, b)
                self.pile.append(result)

        if len(self.pile) != 1:
            raise CalculDruideError("Expression invalide : la pile ne contient pas un seul résultat.")

        return self.pile[0]


class ProgrammeCalculDruide:
    """Programme principal orchestrant tous les services."""

    def __init__(self, chemin_fichier):
        self.lecteur = LecteurFichier(chemin_fichier)
        self.parseur = ParseurExpression()
        self.calculatrice = CalculatriceRPN()

    def executer(self):
        """Exécute toutes les étapes du programme."""
        expression = self.lecteur.lire()
        tokens = self.parseur.parser(expression)
        resultat = self.calculatrice.evaluer(tokens)
        return resultat


if __name__ == "__main__":
    fichier = "texte.txt"
    programme = ProgrammeCalculDruide(fichier)

    try:
        print("Résultat :", programme.executer())
    except CalculDruideError as e:
        print("Erreur :", e)
