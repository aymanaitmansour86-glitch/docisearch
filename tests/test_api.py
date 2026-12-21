import io
import json

import pytest
from fastapi.testclient import TestClient

from docusearch.api import app
from docusearch.stockage import documents

client = TestClient(app)


@pytest.fixture(autouse=True)
def vide():
    for doc_id in list(documents):
        client.delete(f"/api/documents/{doc_id}")


def importer(nom="note.txt", contenu=b"La garantie dure deux ans."):
    return client.post("/api/upload", files={"file": (nom, io.BytesIO(contenu))})


def test_sante_sans_ollama():
    r = client.get("/api/status")
    assert r.status_code == 200 and r.json()["ready"] is False


def test_import_liste_suppression():
    doc = importer().json()
    assert [d["name"] for d in client.get("/api/documents").json()] == ["note.txt"]
    assert client.delete(f"/api/documents/{doc['id']}").status_code == 200
    assert client.get("/api/documents").json() == []


@pytest.mark.parametrize("nom,contenu", [("vide.txt", b""), ("image.exe", b"abc"), ("blanc.txt", b"   "),
                                         ("casse.pdf", b"pas un pdf"), ("casse.docx", b"pas un zip")])
def test_fichiers_refuses(nom, contenu):
    r = importer(nom, contenu)
    assert r.status_code == 400 and r.json()["detail"]


def test_question_vide_ou_sans_document():
    assert client.post("/api/ask", json={"question": "  "}).status_code == 400
    assert client.post("/api/ask", json={"question": "Quoi ?"}).status_code == 400


def test_question_trop_longue():
    r = client.post("/api/ask", json={"question": "a" * 2001})
    assert r.status_code == 422 and isinstance(r.json()["detail"], str)


def test_modele_indisponible():
    importer()
    r = client.post("/api/ask", json={"question": "Durée de la garantie ?"})
    evenements = [json.loads(ligne) for ligne in r.text.splitlines()]
    assert evenements[0]["type"] == "sources"
    assert evenements[0]["sources"][0]["document"] == "note.txt"
    assert evenements[-1]["type"] == "error"
