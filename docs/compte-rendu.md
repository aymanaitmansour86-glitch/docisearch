# Compte rendu de DocuSearch

## Besoin
Interroger ses propres documents en langage naturel, avec des réponses sourcées, sans envoyer les documents à un service externe.

## Choix
- RAG local : découpage en passages de 180 mots (pas de 140), recherche BM25, génération par qwen2:7b via Ollama.
- Document court (12 000 caractères ou moins) : envoyé en entier.
- FastAPI (réponse en streaming), React, SQLite.

## Résultats mesurés
Sur 16 questions posées à un contrat fictif : 12/12 réponses correctes et sourcées, 4/4 refus quand l'information est absente, 39 s en moyenne sans carte graphique. Détails et limites dans `evaluation.md`.

## Limites
Synonymes non gérés par BM25, lenteur sans carte graphique, OCR dépendant de Tesseract, usage individuel.

## Perspectives
Recherche hybride avec embeddings, comptes utilisateurs, extraction des tableaux.

## Organisation
Le dépôt a été réorganisé après le retour de l'enseignant pour suivre la démarche du cours.
