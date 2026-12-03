# gestion-notes
Site du projet : https://gestion-notes-keyce-b3.github.io/gestion-notes/

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

Il faut Python 3.10 ou plus récent et Git.

```
git clone https://github.com/gestion-notes-keyce-b3/gestion-notes.git
cd gestion-notes
```

### Windows

```
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

Dans Git Bash : `source .venv/Scripts/activate` à la place de la 2e ligne.

### Linux

```
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### macOS

```
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Ensuite, activez les hooks du dépôt : `git config core.hooksPath .githooks`.

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --export classement.csv
```

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.

## Exemple

```
python -m gestion_notes donnees/exemple.csv
 1  Carine        17.00  Très bien   Admis
  2  Emmanuel      15.00  Bien        Admis
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  5  Fanta         11.00  Passable    Admis
  6  Daouda         9.33  Ajourné     Ajourné

```