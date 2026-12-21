# Fiche de suivi, semaine 1

Rédigée le : 21 décembre 2026, après coup, lors de la réorganisation du dépôt
Objectif : Cadrer le projet et démarrer le dépôt

## Ce qui a été fait
- Besoin et cahier des charges : interroger ses documents en langage naturel, avec des réponses sourcées, gratuites et confidentielles.
- Choix d'un modèle local (Qwen2 7B avec Ollama) à la place d'une API payante.
- Reprise du dépôt le 21 décembre : `.gitignore`, membres, équipe, dépendances figées, recherche BM25 avec ses premiers tests, contrat d'essai fictif, schéma d'architecture.

## Qui a fait quoi
Répartition déclarée dans le questionnaire du projet :
- Aymane Aitmansour : back-end, recherche BM25, dépôt GitHub et README.
- Ayoub Elidrissi : contexte et conception de l'application.

Les commits du 21 décembre viennent du compte d'Aymane, avec l'aide de Claude (Anthropic).

## Difficultés et décisions
- Coût et confidentialité de l'API en ligne : passage à un modèle local.
- Le premier dépôt ne suivait pas la démarche du cours (deux gros commits le 7 décembre) : code repris étape par étape, sans modifier les anciennes dates.

## Preuve
Branches `s1-1` à `s1-6`, tests de `tests/test_recherche.py`.
