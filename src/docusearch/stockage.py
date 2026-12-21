"""Persistance SQLite des documents."""
import json
import os
import sqlite3

from .config import BASE
from .recherche import decouper

documents = {}


def connexion():
    os.makedirs(os.path.dirname(BASE) or ".", exist_ok=True)
    con = sqlite3.connect(BASE)
    con.execute("""CREATE TABLE IF NOT EXISTS documents (
        id TEXT PRIMARY KEY,
        nom TEXT NOT NULL,
        taille INTEGER NOT NULL,
        pages TEXT NOT NULL,
        ajoute_le TEXT DEFAULT CURRENT_TIMESTAMP
    )""")
    return con


def sauvegarder(doc_id, nom, taille, pages):
    with connexion() as con:
        con.execute("INSERT INTO documents (id, nom, taille, pages) VALUES (?, ?, ?, ?)",
                    (doc_id, nom, taille, json.dumps(pages, ensure_ascii=False)))


def effacer(doc_id):
    with connexion() as con:
        con.execute("DELETE FROM documents WHERE id = ?", (doc_id,))


def creer_document(doc_id, nom, taille, pages):
    return {
        "id": doc_id,
        "name": nom,
        "size": taille,
        "pages": len(pages) if pages[0][0] else None,
        "passages": decouper(pages),
    }


def charger_documents():
    with connexion() as con:
        lignes = con.execute("SELECT id, nom, taille, pages FROM documents ORDER BY ajoute_le").fetchall()
    for doc_id, nom, taille, pages in lignes:
        pages = [tuple(p) for p in json.loads(pages)]
        documents[doc_id] = creer_document(doc_id, nom, taille, pages)
