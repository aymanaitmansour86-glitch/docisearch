# DocuSearch – Recherche documentaire IA

Membres : Aymane Aitmansour et Ayoub Elidrissi (rôles dans [docs/equipe.md](docs/equipe.md)).  
Encadrant : M. Abderrahim Larhlimi.

Application web qui permet d'importer des documents (PDF, DOCX, TXT) et de poser des questions dessus.
L'IA répond uniquement à partir du contenu des documents et affiche les passages utilisés (avec la page pour les PDF).

L'IA tourne en local avec **Ollama** : gratuit, sans clé API et sans internet.

![Une réponse avec sa source](docs/capture.png)

## Technologies

- Backend : Python, FastAPI
- Frontend : React (Vite)
- IA : Ollama (modèle `qwen2:7b`)

## Fonctionnement

1. Le document est lu (pypdf pour les PDF) puis découpé en passages.
2. À chaque question, les passages les plus pertinents sont retrouvés avec l'algorithme **BM25**.
   Pour un petit document, tout le texte est utilisé.
3. Ces passages sont envoyés au modèle avec la question ; la réponse est affichée en direct (streaming)
   avec des numéros de sources cliquables.

## Fonctionnalités

- Import de PDF, Word (.docx) et texte, avec OCR des PDF scannés (si Tesseract est installé)
- Documents sauvegardés dans une base SQLite (`data/documents.db`) : ils restent après un redémarrage
- Questions de suivi : les derniers échanges sont envoyés au modèle (« et combien a-t-elle coûté ? »)
- Historique des conversations, sauvegardé dans le navigateur
- Export d'une réponse et de ses sources en texte (.txt) ou en PDF
- Thème clair / sombre, affichage adapté au téléphone

## Structure

```
src/docusearch/   api.py, lecture.py, recherche.py, stockage.py, llm.py, config.py
frontend/         interface React (Vite)
tests/            tests pytest
data/             document d'essai fictif et jeu d'évaluation
scripts/          evaluate.py
docs/             équipe, architecture, évaluation, suivi, compte rendu, soutenance
```

## Lancement en une commande (Docker)

```
docker compose up --build
```

Puis ouvrir http://localhost:8000. Le premier lancement télécharge le modèle (plusieurs Go).

## Installation sans Docker (Windows)

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
ollama pull qwen2:7b
cd frontend && npm ci && npm run build && cd ..
uvicorn docusearch.api:app --app-dir src --port 8000
```

Ouvrir http://localhost:8000. Pour développer l'interface : `npm run dev` dans `frontend/`.

## Tests et évaluation

```
ruff check .
pytest -q
python scripts/evaluate.py          # recherche seule
python scripts/evaluate.py --llm    # réponses complètes, Ollama lancé
```

## Limites

- Recherche par mots (BM25) : un synonyme peut faire manquer un passage.
- Le refus des questions hors document dépend de la consigne donnée au modèle.
- Lent sans carte graphique.
- Pas de comptes utilisateurs.

## Changer de modèle

Copier `.env.example` en `.env` et modifier `OLLAMA_MODEL`.

## Routes

| Méthode | Route | Description |
|---|---|---|
| GET | /api/status | état d'Ollama, du modèle et de l'OCR |
| POST | /api/upload | importer un fichier |
| GET | /api/documents | liste des documents |
| DELETE | /api/documents/{id} | supprimer un document |
| POST | /api/ask | poser une question, avec l'historique (réponse en streaming) |
