from unittest.mock import MagicMock, patch

import pytest

from joueur import Joueur
from menu import Menu


def test_menu_afficher_titre_du_jeu(capsys):
    m = Menu()
    m.afficher_titre_du_jeu()
    captured = capsys.readouterr()
    assert "L'HOMME" in captured.out
    assert "AU BRAS D'OR" in captured.out


def test_selectionner_un_joueur():
    m = Menu()
    j1 = Joueur(nom="Player1", lieu="L1", objets=[])
    j2 = Joueur(nom="Player2", lieu="L2", objets=[])
    all_joueurs = [j1, j2]

    with patch("builtins.input", side_with=None, return_value="0"):
        selected = m.selectionner_un_joueur(all_joueurs)
        assert selected == j1

    with patch("builtins.input", side_with=None, return_value="1"):
        selected = m.selectionner_un_joueur(all_joueurs)
        assert selected == j2

    with patch("builtins.input", side_with=None, return_value="2"):
        selected = m.selectionner_un_joueur(all_joueurs)
        assert selected is None


@patch("menu.get_all_joueurs")
@patch("builtins.input")
@patch("menu.clear")
def test_menu_principal_nouvelle_partie(mock_clear, mock_input, mock_get_all_joueurs):
    m = Menu()
    mock_get_all_joueurs.return_value = []
    # Mock input sequence: "1" for Nouvelle Partie, then "TestName" for player name
    mock_input.side_effect = ["1", "TestName"]

    with patch("joueur.Joueur.sauvegarder_joueur") as mock_save:
        j = m.menu_principal()
        assert j.nom == "TestName"
        assert j.lieu == "introduction"
        mock_save.assert_called_once()


@patch("menu.get_all_joueurs")
@patch("builtins.input")
@patch("menu.clear")
def test_menu_principal_quitter(mock_clear, mock_input, mock_get_all_joueurs):
    m = Menu()
    mock_get_all_joueurs.return_value = []
    # Mock input: "5" for Quitter
    mock_input.return_value = "5"

    with patch("sys.exit") as mock_exit:
        m.menu_principal()
        mock_exit.assert_called_once()
