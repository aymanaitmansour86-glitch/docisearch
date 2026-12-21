# Fiche de suivi, semaine 2

Rédigée le : 21 décembre 2026, après coup, lors de la réorganisation du dépôt
Objectif : Version minimale de bout en bout

## Ce qui a été fait
- Version complète publiée le 7 décembre : import, recherche, réponse en streaming, sources, SQLite, OCR.
- Réorganisation le 21 décembre : `backend/main.py` séparé en modules dans `src/docusearch`, API testée, script d'évaluation, intégration continue.
- Correction du clic sur une citation : le passage choisi reste affiché.

## Qui a fait quoi
Répartition déclarée dans le questionnaire du projet :
- Aymane Aitmansour : API FastAPI, lecture des documents, BM25, connexion à Ollama, SQLite, OCR, tests de l'API.
- Ayoub Elidrissi : interface React, streaming côté interface, citations cliquables, historique, export, tests de l'interface.

Les commits du 21 décembre viennent du compte d'Aymane, avec l'aide de Claude (Anthropic).

## Difficultés et décisions
- Un passage pertinent isolé était écarté par la recherche : défaut trouvé par un test, puis corrigé.
- Bibliothèque Word bloquée sur le poste : lecture des DOCX réécrite avec zipfile et XML.
- Le clic sur une citation remontait jusqu'à la réponse et effaçait le choix : propagation du clic arrêtée.

## Preuve
Commits `9e61bcf` et `6d800a0` du 7 décembre, branches `s2-1` à `s2-6`, capture `docs/capture.png`.
