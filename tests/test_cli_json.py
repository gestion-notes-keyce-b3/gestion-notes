import json

from gestion_notes.__main__ import main
from gestion_notes.export import exporter_json


def test_exporter_json(tmp_path):
    sortie = tmp_path / "classement.json"
    exporter_json([(1, "Abena", 13.0)], sortie)
    donnees = json.loads(sortie.read_text(encoding="utf-8"))
    assert donnees == [{"rang": 1, "nom": "Abena", "moyenne": 13.0, "mention": "Assez bien"}]


def test_option_json(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\n", encoding="utf-8")
    sortie = tmp_path / "classement.json"
    main([str(fichier), "--json", str(sortie)])
    assert json.loads(sortie.read_text(encoding="utf-8"))[0]["nom"] == "Abena"
