"""Consigne système et appel au modèle Ollama."""
import json
import re

import httpx

from .config import HISTORIQUE_MAX, OLLAMA_MODEL, OLLAMA_URL

PROMPT = """Tu es un assistant de recherche documentaire.
Tu réponds à la question en utilisant UNIQUEMENT les extraits du document donnés ci-dessous.
Après chaque information, indique le numéro de l'extrait entre crochets, par exemple [1] ou [2].
Si la réponse n'est pas dans les extraits, réponds exactement : "Cette information ne figure pas dans le document."
La conversation précédente sert seulement à comprendre la question (par exemple "et en 2030 ?") :
la réponse vient toujours des extraits, avec leurs numéros entre crochets.
N'invente rien. Réponds en français, de façon claire et structurée."""


def preparer_historique(historique):
    """Garde les derniers messages, sans les numéros de sources (ils ne veulent plus rien dire)."""
    messages = []
    for e in historique[-HISTORIQUE_MAX:]:
        if e.role not in ("user", "assistant") or not e.content.strip():
            continue
        texte = re.sub(r"\s*\[\d+(?:\s*,\s*\d+)*\]", "", e.content).strip()
        messages.append({"role": e.role, "content": texte[:1500]})
    return messages


async def generer(question, sources, extraits, historique):
    """Flux NDJSON : les sources, puis la réponse du modèle mot à mot."""
    yield json.dumps({"type": "sources", "sources": sources}) + "\n"
    corps = {
        "model": OLLAMA_MODEL,
        "stream": True,
        "options": {"temperature": 0.2, "num_ctx": 8192},
        "messages": [
            {"role": "system", "content": PROMPT},
            *historique,
            {"role": "user", "content": f"EXTRAITS DU DOCUMENT :\n\n{extraits}\n\nQUESTION : {question}"},
        ],
    }
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(300, connect=5)) as client:
            async with client.stream("POST", f"{OLLAMA_URL}/api/chat", json=corps) as r:
                if r.status_code != 200:
                    await r.aread()
                    raise RuntimeError(r.json().get("error", f"erreur {r.status_code}"))
                async for ligne in r.aiter_lines():
                    if not ligne:
                        continue
                    morceau = json.loads(ligne)
                    texte = morceau.get("message", {}).get("content", "")
                    if texte:
                        yield json.dumps({"type": "token", "text": texte}) + "\n"
                    if morceau.get("done"):
                        break
        yield json.dumps({"type": "done"}) + "\n"
    except httpx.ConnectError:
        yield json.dumps({"type": "error", "message": "Ollama n'est pas lancé. Démarrez l'application Ollama."}) + "\n"
    except Exception as e:
        yield json.dumps({"type": "error", "message": f"Erreur du modèle : {e}"}) + "\n"
