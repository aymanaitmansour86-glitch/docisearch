"""API FastAPI : routes, validation et service de l'interface compilée."""
import uuid

import httpx
from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .config import MAX_QUESTION, MAX_SIZE, OLLAMA_MODEL, OLLAMA_URL, RACINE
from .lecture import lire_fichier, ocr_disponible
from .llm import generer, preparer_historique
from .recherche import choisir_passages
from .stockage import charger_documents, creer_document, documents, effacer, sauvegarder

app = FastAPI(title="DocuSearch")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

charger_documents()


@app.exception_handler(RequestValidationError)
async def requete_invalide(request: Request, exc: RequestValidationError):
    # même format que les autres erreurs : {"detail": "message"}
    return JSONResponse({"detail": "Requête invalide (champ manquant ou trop long)."}, status_code=422)


@app.get("/api/status")
async def status():
    try:
        async with httpx.AsyncClient(timeout=3) as client:
            r = await client.get(f"{OLLAMA_URL}/api/tags")
            modeles = [m["name"] for m in r.json().get("models", [])]
    except Exception:
        return {"ollama": False, "model": OLLAMA_MODEL, "ready": False, "ocr": ocr_disponible()}
    return {"ollama": True, "model": OLLAMA_MODEL, "ready": OLLAMA_MODEL in modeles, "ocr": ocr_disponible()}


@app.post("/api/upload")
async def upload(file: UploadFile = File(...)):
    data = await file.read()
    if not data:
        raise HTTPException(400, "Fichier vide.")
    if len(data) > MAX_SIZE:
        raise HTTPException(400, "Fichier trop volumineux (25 Mo max).")

    pages = lire_fichier(file.filename, data)
    doc_id = uuid.uuid4().hex[:12]
    doc = creer_document(doc_id, file.filename, len(data), pages)
    if not doc["passages"]:
        raise HTTPException(400, "Le document ne contient pas de texte.")

    sauvegarder(doc_id, file.filename, len(data), pages)
    documents[doc_id] = doc
    return infos(doc)


def infos(d):
    return {"id": d["id"], "name": d["name"], "size": d["size"], "pages": d["pages"]}


@app.get("/api/documents")
def liste_documents():
    return [infos(d) for d in documents.values()]


@app.delete("/api/documents/{doc_id}")
def supprimer_document(doc_id: str):
    if doc_id not in documents:
        raise HTTPException(404, "Document introuvable.")
    del documents[doc_id]
    effacer(doc_id)
    return {"ok": True}


class Echange(BaseModel):
    role: str
    content: str


class Question(BaseModel):
    question: str = Field(max_length=MAX_QUESTION)
    document_ids: list[str] = []
    historique: list[Echange] = []


@app.post("/api/ask")
async def ask(q: Question):
    question = q.question.strip()
    if not question:
        raise HTTPException(400, "La question est vide.")

    ids = q.document_ids or list(documents)
    docs = [documents[i] for i in ids if i in documents]
    if not docs:
        raise HTTPException(400, "Aucun document chargé.")

    historique = preparer_historique(q.historique)

    # pour une question de suivi ("et en 2030 ?"), on cherche aussi avec la question précédente
    precedente = next((m["content"] for m in reversed(historique) if m["role"] == "user"), "")
    passages = choisir_passages(f"{precedente} {question}", docs)
    sources = [
        {"number": i + 1, "document": p["document"], "page": p["page"], "text": p["texte"]}
        for i, p in enumerate(passages)
    ]
    extraits = "\n\n".join(
        f"[{s['number']}] ({s['document']}{', page ' + str(s['page']) if s['page'] else ''})\n{s['text']}"
        for s in sources
    )

    return StreamingResponse(generer(question, sources, extraits, historique),
                             media_type="application/x-ndjson")


_interface = RACINE / "frontend" / "dist"
if _interface.is_dir():
    app.mount("/", StaticFiles(directory=_interface, html=True), name="interface")
