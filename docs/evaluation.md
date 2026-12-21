# Évaluation

Jeu d'essai : `data/contrat_maintenance.txt` (fictif) et `data/jeu_evaluation.json`
(12 questions avec réponse, 4 sans réponse dans le document).

| Critère | Résultat |
|---|---|
| Passage attendu retrouvé (BM25) | 12/12 |
| Réponses contenant l'attendu | 12/12 |
| Réponses avec source citée | 12/12 |
| Passage cité contenant bien la réponse | 12/12 |
| Refus sur question hors document | 4/4 |
| Temps moyen | 39 s (de 3 à 100 s) |

Reproduire : `python scripts/evaluate.py` puis `python scripts/evaluate.py --llm` (Ollama lancé).

Mesure du 21 décembre 2026 avec qwen2:7b, sur un portable sans carte graphique (16 Go de mémoire).

Limites de la mesure :
- un seul document fictif et court, rédigé pour le test ;
- une seule exécution, alors que les réponses du modèle peuvent varier ;
- temps relevés dans le journal d'Ollama sur 15 questions : la seizième a été interrompue par la mise en veille
  du PC. D'autres programmes tournaient en même temps. Les refus vont plus vite (3 à 4 s) quand Ollama a déjà
  lu les mêmes passages.
