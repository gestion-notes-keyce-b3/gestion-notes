from gestion_notes.__main__ import main


def test_stats_affichees_apres_le_classement(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr().out
    assert "Moyenne de la promotion" in sortie
    assert "Taux de réussite" in sortie
    