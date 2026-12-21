"""Réglages lus dans l'environnement (voir .env.example)."""
import os
import shutil
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

RACINE = Path(__file__).resolve().parents[2]
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2:7b")
TESSERACT = (os.getenv("TESSERACT_CMD") or shutil.which("tesseract")
             or r"C:\Program Files\Tesseract-OCR\tesseract.exe")
BASE = os.getenv("DOCUSEARCH_DB", str(RACINE / "data" / "documents.db"))
MAX_SIZE = 25 * 1024 * 1024
MAX_QUESTION = 2000   # caractères
TEXTE_COURT = 12000   # en dessous, on envoie tout le document au modèle
NB_PASSAGES = 6
HISTORIQUE_MAX = 4    # nombre de messages précédents envoyés au modèle
