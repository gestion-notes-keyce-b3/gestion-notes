import json

from gestion_notes.export import exporter_json


def test_exporter_json(tmp_path):
    sortie = tmp_path / "classement.json"
    exporter_json([(1, "Abena", 13.0)], sortie)
    donnees = json.loads(sortie.read_text(encoding="utf-8"))
    assert donnees == [{"rang": 1, "nom": "Abena", "moyenne": 13.0, "mention": "Assez bien"}]
