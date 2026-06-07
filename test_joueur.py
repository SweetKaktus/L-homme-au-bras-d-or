import pytest
from joueur import Joueur, get_all_joueurs
from tinydb import TinyDB
from tinydb.storages import MemoryStorage


@pytest.fixture
def mock_db(monkeypatch):
    """Fixture to mock the TinyDB database using MemoryStorage."""
    mock_db = TinyDB(storage=MemoryStorage)
    # Patch the DB attribute in the Joueur class
    monkeypatch.setattr(Joueur, "DB", mock_db)
    return mock_db


def test_joueur_init():
    j = Joueur(nom="TestPlayer", lieu="start", objets=["item1", "ITEM2"])
    assert j.nom == "TestPlayer"
    assert j.lieu == "start"
    assert j.objets == ["item1", "item2"]


def test_sauvegarder_joueur(mock_db):
    j = Joueur(nom="TestPlayer", lieu="start", objets=[])
    res = j.sauvegarder_joueur()
    assert res != -1
    assert len(mock_db.all()) == 1
    assert mock_db.all()[0]["nom"] == "TestPlayer"


def test_sauvegarder_joueur_duplicate(mock_db):
    j = Joueur(nom="TestPlayer", lieu="start", objets=[])
    j.sauvegarder_joueur()
    res = j.sauvegarder_joueur()
    assert res == -1
    assert len(mock_db.all()) == 1


def test_supprimer_joueur(mock_db):
    j = Joueur(nom="TestPlayer", lieu="start", objets=[])
    j.sauvegarder_joueur()
    res = j.supprimer_joueur()
    assert res != [-1]
    assert len(mock_db.all()) == 0


def test_supprimer_joueur_non_existent(mock_db):
    j = Joueur(nom="NonExistent", lieu="start", objets=[])
    res = j.supprimer_joueur()
    assert res == [-1]


def test_supprimer_joueur_dummy(mock_db):
    j = Joueur(nom="dummy", lieu="start", objets=[])
    j.sauvegarder_joueur()
    res = j.supprimer_joueur()
    assert res == [-1]
    assert len(mock_db.all()) == 1


def test_mettre_a_jour_le_lieu(mock_db):
    j = Joueur(nom="TestPlayer", lieu="start", objets=[])
    j.sauvegarder_joueur()
    j.mettre_a_jour_le_lieu("new_location")
    assert j.lieu == "new_location"
    assert mock_db.all()[0]["lieu"] == "new_location"


def test_mettre_a_jour_les_objets(mock_db):
    j = Joueur(nom="TestPlayer", lieu="start", objets=[])
    j.sauvegarder_joueur()
    j.mettre_a_jour_les_objets(["item1", "item2"])
    assert j.objets == ["item1", "item2"]
    assert mock_db.all()[0]["objets"] == ["item1", "item2"]


def test_get_all_joueurs(mock_db):
    j1 = Joueur(nom="P1", lieu="L1", objets=[])
    j2 = Joueur(nom="P2", lieu="L2", objets=[])
    j1.sauvegarder_joueur()
    j2.sauvegarder_joueur()

    joueurs = get_all_joueurs()
    assert len(joueurs) == 2
    assert any(j.nom == "P1" for j in joueurs)
    assert any(j.nom == "P2" for j in joueurs)
