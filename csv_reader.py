# csv_reader.py
import os
import logging
from typing import List, Dict

# -----------------------
# Exceptions
# -----------------------
class CsvException(Exception):
    """Exception générale pour les erreurs CSV."""
    pass

class FichierIntrouvableException(CsvException):
    """Le fichier est introuvable."""
    pass

class LigneInvalideException(CsvException):
    """Format de ligne invalide (nombre de colonnes incorrect ou contenu invalide)."""
    def __init__(self, message: str, ligne_num: int = None, ligne: str = None):
        self.ligne_num = ligne_num
        self.ligne = ligne
        super().__init__(message)

class PrixNegatifException(CsvException):
    """Le prix est négatif ou égal à zéro."""
    def __init__(self, message: str, ligne_num: int = None, prix_val: str = None):
        self.ligne_num = ligne_num
        self.prix_val = prix_val
        super().__init__(message)

# -----------------------
# Logger (facultatif)
# -----------------------
logger = logging.getLogger("csv_reader")
logger.setLevel(logging.DEBUG)
if not logger.handlers:
    fh = logging.FileHandler("erreurs.log", encoding="utf-8")
    fh.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)
    logger.addHandler(fh)

# -----------------------
# Fonction charger_csv
# -----------------------
def charger_csv(chemin: str) -> List[Dict[str, object]]:
    """
    Lit un fichier CSV d'articles au format id;nom;prix.
    Retourne une liste de dicts: {"id": str, "nom": str, "prix": float}
    Lève:
        FichierIntrouvableException
        LigneInvalideException
        PrixNegatifException
    """
    if not os.path.exists(chemin):
        msg = f"Fichier introuvable: {chemin}"
        logger.error(msg)
        raise FichierIntrouvableException(msg)

    articles = []
    with open(chemin, "r", encoding="utf-8") as f:
        for idx, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if line == "":
                # ligne vide : ignorer
                continue

            # découpage
            parts = line.split(";")
            if len(parts) != 3:
                msg = f"Ligne {idx} invalide: attendu 3 colonnes, obtenu {len(parts)}. Contenu: '{line}'"
                logger.error(msg)
                raise LigneInvalideException(msg, ligne_num=idx, ligne=line)

            id_val, nom_val, prix_str = parts[0].strip(), parts[1].strip(), parts[2].strip()

            # vérifier que les champs id et nom ne sont pas vides (optionnel mais raisonnable)
            if id_val == "" or nom_val == "":
                msg = f"Ligne {idx} invalide: 'id' ou 'nom' vide. Contenu: '{line}'"
                logger.error(msg)
                raise LigneInvalideException(msg, ligne_num=idx, ligne=line)

            # convertir le prix en float
            try:
                prix_val = float(prix_str)
            except ValueError:
                msg = f"Ligne {idx} invalide: prix non numérique ('{prix_str}'). Contenu: '{line}'"
                logger.error(msg)
                raise LigneInvalideException(msg, ligne_num=idx, ligne=line)

            # valider que le prix est strictement > 0
            if prix_val <= 0:
                msg = f"Ligne {idx} invalide: prix doit être > 0 (trouvé {prix_val}). Contenu: '{line}'"
                logger.error(msg)
                raise PrixNegatifException(msg, ligne_num=idx, prix_val=prix_str)

            # si tout est OK, ajouter le dictionnaire
            article = {"id": id_val, "nom": nom_val, "prix": prix_val}
            articles.append(article)

    return articles
