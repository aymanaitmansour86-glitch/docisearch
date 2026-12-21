# Architecture

```mermaid
flowchart LR
  U[Utilisateur] --> R[Interface React]
  R -->|/api| A[FastAPI]
  A --> L[Lecture PDF, DOCX, TXT, OCR]
  A --> B[Recherche BM25]
  A --> S[(SQLite)]
  A --> O[Ollama qwen2:7b]
```
