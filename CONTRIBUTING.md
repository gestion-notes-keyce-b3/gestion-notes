# Contribuer à gestion-notes

## Avant de commencer

1. Configurez votre identité Git avec l'adresse e-mail de votre compte GitHub :

```
git config user.name "Prénom Nom"
git config user.email "adresse-associée-à-votre-compte-github"
```

2. Activez les hooks partagés (une fois par clone) :

```
git config core.hooksPath .githooks
```

Ils refusent un message qui ne suit pas Conventional Commits, un fichier .env,
une clé privée et tout fichier de plus de 5 Mo.

3. Installez le projet :

```
python -m venv .venv
source .venv/bin/activate   # Windows Git Bash : source .venv/Scripts/activate
pip install -e ".[dev]"
```

## Branches (GitFlow)

- main : versions publiées. Reçoit uniquement release/* et hotfix/*.
- develop : intégration, branche par défaut.
- feature/<numéro>-<sujet> et fix/<numéro>-<sujet> : une issue = une branche, depuis develop.
- release/<version> : préparation d'une version, depuis develop.
- hotfix/<version> : correctif en production, depuis main.

Personne ne pousse directement sur main ni sur develop. Pas de push --force sur une
branche partagée.

## Messages de commit (Conventional Commits)

Format : type(portée): description

Types : feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert

Exemple : feat(notes): moyenne pondérée

Un commit = une modification logique. Pas de « wip », « update » ni « correction ».

## Pull requests

- Nettoyez la branche avant la revue : git rebase -i develop
- La PR vise develop, son titre suit le format des commits, sa description contient
  « Closes #<numéro> » et la rubrique « Assistance IA ».
- Elle est relue par un autre membre (commentaires réels, décision explicite).
- Elle est fusionnée par son auteur quand la CI est verte et qu'il y a 1 approbation.
- Mode de fusion : merge commit.

## Revue

Lire tout le diff, commenter au moins une ligne, vérifier Closes, tests, messages,
absence de secret et de fichier généré, puis Approve ou Request changes.

## Intelligence artificielle

Les outils d'IA sont autorisés pour écrire du code. Signalez-le dans la PR. Vous devez
pouvoir expliquer chaque ligne.

## Secrets

Aucun secret dans le dépôt, même pour un essai. Si un secret est poussé, révoquez-le
d'abord, puis prévenez l'équipe.
