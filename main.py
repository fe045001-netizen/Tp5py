from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def main():
    chemin = "articles.csv"

    try:
        articles = charger_csv(chemin)
        print("Articles chargés avec succès :")
        for a in articles:
            print(a)

    except FichierIntrouvableException:
        print("Erreur : Le fichier n'existe pas.")

    except LigneInvalideException as e:
        print(f"Erreur : Format de ligne incorrect. {e}")

    except PrixNegatifException as e:
        print(f"Erreur : Prix négatif détecté. {e}")

if __name__ == "__main__":
    main()

