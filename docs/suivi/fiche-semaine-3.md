# Fiche de suivi, semaine 3

Rédigée le : 21 décembre 2026
Objectif : Finir, vérifier, documenter, livrer

## Ce qui a été fait
- 10 tests de cas limites ajoutés, soit 24 tests au total.
- Réponses du modèle mesurées sur 16 questions : 12/12 réponses correctes et sourcées, 4/4 refus, 39 s en moyenne.
- Image Docker construite et testée : import, OCR d'une page scannée simulée, données gardées après un redémarrage.
- README, évaluation, compte rendu et diapositives mis à jour.

## Qui a fait quoi
- Aymane Aitmansour : commits de la semaine depuis son compte. Tests, mesures, image Docker et documentation préparés avec l'aide de Claude (Anthropic).
- Ayoub Elidrissi : présentation PowerPoint d'origine et première évaluation des réponses (répartition déclarée dans le questionnaire).

## Difficultés et décisions
- Lenteur sans carte graphique : affichage en streaming, et modèle chargé avant la démonstration.
- Mise en veille du PC pendant la mesure : la question concernée est exclue du temps moyen.
- Connexion trop lente pour télécharger l'image d'Ollama : `docker compose up` complet pas encore vérifié. L'image de l'application a été testée avec l'Ollama du poste.

## Preuve
Branches `s3-1` à `s3-5`, `docs/evaluation.md`, `tests/test_cas_limites.py`.
