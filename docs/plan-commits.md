# Plan des commits

Un push par ligne : branche, pull request relue par un autre membre, fusion dans main.
Alterner les auteurs ; chacun committe depuis son propre compte. Dates réelles uniquement.

| Push | Contenu |
|---|---|
| S1-1 | README.md, .gitignore, dossiers |
| S1-2 | docs/equipe.md (un commit par membre) |
| S1-3 | requirements*.txt, .env.example, pyproject.toml |
| S1-4 | src/docusearch/__init__.py, config.py, recherche.py, tests/test_recherche.py |
| S1-5 | data/, docs/architecture.md |
| S1-6 | docs/suivi/fiche-semaine-1.md |
| S2-1 | src/docusearch/lecture.py, stockage.py, llm.py |
| S2-2 | scripts/evaluate.py |
| S2-3 | src/docusearch/api.py, tests/conftest.py, tests/test_api.py, .vscode/settings.json (supprimer backend/) |
| S2-4 | frontend/src/components/Markdown.jsx (clic sur les citations), docs/capture.png |
| S2-5 | .github/workflows/ci.yml |
| S2-6 | docs/suivi/fiche-semaine-2.md |
| S3-1 | tests/test_cas_limites.py |
| S3-2 | docs/evaluation.md complété avec les mesures du modèle |
| S3-3 | Dockerfile, docker-compose.yml, .dockerignore |
| S3-4 | README.md, CHANGELOG.md |
| S3-5 | fiche-semaine-3.md, compte-rendu.md, soutenance.pptx |
| S3-6 | tag v1.0.0 et release |

Format du message : `S2-3 : ajouter la route principale et ses tests`.
Le code existe déjà sur main : les commits S1 et S2 réorganisent ce code, le dire dans la pull request.
