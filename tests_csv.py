# tests_csv.py
import pytest
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)

def test_csv_valide(tmp_path):
    content = """1;Stylo;1.5
2;Cahier;3.2
3;Gomme;0.5
"""
    file = tmp_path / "valide.csv"
    file.write_text(content, encoding="utf-8")

    articles = charger_csv(str(file))
    assert isinstance(articles, list)
    assert len(articles) == 3
    assert articles[0]["id"] == "1"
    assert articles[0]["nom"] == "Stylo"
    assert articles[0]["prix"] == 1.5

def test_fichier_introuvable():
    with pytest.raises(FichierIntrouvableException):
        charger_csv("fichier_qui_n_existe_pas.csv")

def test_prix_non_numerique(tmp_path):
    content = "1;Produit;abc\n"
    file = tmp_path / "prix_texte.csv"
    file.write_text(content, encoding="utf-8")

    with pytest.raises(LigneInvalideException):
        charger_csv(str(file))

def test_prix_negatif(tmp_path):
    content = "1;Produit;-2.5\n"
    file = tmp_path / "prix_negatif.csv"
    file.write_text(content, encoding="utf-8")

    with pytest.raises(PrixNegatifException):
        charger_csv(str(file))

def test_colonnes_incorrectes(tmp_path):
    # 2 colonnes
    file1 = tmp_path / "moins_col.csv"
    file1.write_text("1;Produit\n", encoding="utf-8")

    # 4 colonnes
    file2 = tmp_path / "plus_col.csv"
    file2.write_text("1;Produit;1.0;extra\n", encoding="utf-8")

    with pytest.raises(LigneInvalideException):
        charger_csv(str(file1))

    with pytest.raises(LigneInvalideException):
        charger_csv(str(file2))
