from unittest.mock import MagicMock, patch

import pytest

from game import Game
from joueur import Joueur
from lieu import Lieu


@pytest.fixture
def mock_game():
    with patch("game.Game.demarrer_jeu"):
        j = Joueur(nom="Test", lieu="auberge", objets=[])
        l = Lieu(
            titre="auberge",
            textes={"defaut": "Une auberge.", "cle": "Une auberge avec une cle."},
            objets={"defaut": ["pelle"]},
            issues={"defaut": {"n": "foret"}},
        )
        g = Game(lieu_actuel=l, joueur=j)
        return g, j, l


def test_afficher_texte_lieu_actuel_defaut(mock_game):
    g, j, l = mock_game
    assert g.afficher_texte_lieu_actuel() == "une auberge."


def test_afficher_texte_lieu_actuel_priorite(mock_game):
    g, j, l = mock_game
    j.objets = ["pelle"]  # Not in OBJET_PRIORITE at first but let's check game.py
    # OBJET_PRIORITE = ["bras en or", "cle du cimetiere", "barre a mine", "pelle", "cle de l'auberge"]

    # Let's use an object from OBJET_PRIORITE that is also in l.textes
    l.textes["pelle"] = "vous voyez mieux avec la pelle."
    j.objets = ["pelle"]
    assert g.afficher_texte_lieu_actuel() == "vous voyez mieux avec la pelle."


def test_charger_issues_disponibles(mock_game):
    g, j, l = mock_game
    g.charger_issues_disponibles()
    assert g.issues_disponibles == {"n": "foret"}

    # Test with priority object
    l.issues["pelle"] = {"s": "cave"}
    j.objets = ["pelle"]
    g.charger_issues_disponibles()
    assert g.issues_disponibles == {"s": "cave"}


def test_charger_cle_objets(mock_game):
    g, j, l = mock_game
    g.charger_cle_objets()
    assert g.cle_objets == "defaut"

    l.objets["pelle"] = ["tresor"]
    j.objets = ["pelle"]
    g.charger_cle_objets()
    assert g.cle_objets == "pelle"


def test_prendre_un_objet(mock_game):
    g, j, l = mock_game
    g.cle_objets = "defaut"
    # Mock input and print_letters_slowly_for_game_instructions
    with (
        patch("builtins.input"),
        patch("game.print_letters_slowly_for_game_instructions"),
    ):
        g.prendre_un_objet("pelle")
        assert "pelle" in j.objets
        assert "pelle" not in l.objets["defaut"]


def test_choisir_une_direction_valide(mock_game):
    g, j, l = mock_game
    g.issues_disponibles = {"n": "foret"}

    # Mock all_lieux in game.py
    l_foret = Lieu(titre="foret", textes={}, objets={}, issues={})
    with (
        patch("game.all_lieux", [l_foret]),
        patch("builtins.input"),
        patch("game.print_letters_slowly_for_game_instructions"),
    ):
        new_l = g.choisir_une_direction("n")
        assert new_l == l_foret


def test_choisir_une_direction_invalide(mock_game):
    g, j, l = mock_game
    g.issues_disponibles = {"n": "foret"}
    with (
        patch("builtins.input"),
        patch("game.print_letters_slowly_for_game_instructions"),
    ):
        new_l = g.choisir_une_direction("s")
        assert new_l is None
