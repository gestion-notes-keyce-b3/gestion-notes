# Checklist finale — Rendu du projet Gestion-notes 1.0

## Dépôt et branches
- [ ] Branche par défaut = `develop`
- [ ] Branches `main` et `develop` protégées (ruleset actif)
- [ ] Pas de push direct possible sur `main`/`develop`
- [ ] `develop` à jour, CI verte

## Code et tests
- [ ] `pytest` passe en local sur `develop`
- [ ] `ruff check .` passe
- [ ] CI verte sur la dernière PR fusionnée
- [ ] Toutes les fonctionnalités sont fusionnées (moyenne vide, mention Excellent, moyenne pondérée, export JSON, Admis/Ajourné, -tri)

## Documentation
- [ ] README complet (installation, usage, tests)
- [ ] EQUIPE.md rempli (une ligne par membre avec login GitHub)
- [ ] Wiki à jour
- [ ] Site GitHub Pages accessible
- [ ] `docs/projects.md`, `docs/discussions.md`, `docs/statistiques.md` présents

## Automatisations
- [ ] Workflow CI (tests + lint) actif sur les PR
- [ ] Workflow release actif
- [ ] Workflow site actif
- [ ] Dependabot configuré
- [ ] Hooks installés (`git config core.hooksPath .githooks`)

## Version
- [ ] Branche `release/1.0.0` fusionnée dans `main`
- [ ] Tag annoté `v1.0.0` créé et poussé
- [ ] Release GitHub `v1.0.0` publiée
- [ ] Report dans `develop` fait

## Sécurité
- [ ] Aucun secret, mot de passe, fichier `.env` dans le dépôt
- [ ] Aucun `git push --force` sur `main`/`develop` dans l'historique

## Soutenance
- [ ] Chacun sait expliquer sa PR et faire une manipulation Git en direct
- [ ] Répétition faite
- [ ] Heure de remise notée : __________
