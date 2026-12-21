"""Évaluation sur data/jeu_evaluation.json.

python scripts/evaluate.py          # recherche BM25 seule, sans modèle
python scripts/evaluate.py --llm    # réponses complètes (Ollama doit tourner)
"""
import argparse
import asyncio
import json
import re
import sys
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "src"))

from docusearch.llm import generer
from docusearch.recherche import choisir_passages, decouper, normaliser

REFUS = "ne figure pas dans le document"


async def repondre(question, passages):
    sources = [{"number": i + 1, "document": p["document"], "page": p["page"], "text": p["texte"]}
               for i, p in enumerate(passages)]
    extraits = "\n\n".join(f"[{s['number']}] {s['text']}" for s in sources)
    texte = ""
    async for ligne in generer(question, sources, extraits, []):
        ev = json.loads(ligne)
        if ev["type"] == "error":
            sys.exit(ev["message"])
        texte += ev["text"] if ev["type"] == "token" else ""
    return texte


async def main(llm):
    contenu = (RACINE / "data/contrat_maintenance.txt").read_text(encoding="utf-8")
    doc = {"name": "contrat_maintenance.txt", "passages": decouper([(None, contenu)])}
    cas = json.loads((RACINE / "data/jeu_evaluation.json").read_text(encoding="utf-8"))
    presents = [c for c in cas if c["attendu"]]
    absents = [c for c in cas if not c["attendu"]]

    def contient(texte, attendu):
        return normaliser(attendu) in normaliser(texte)

    trouves = sum(any(contient(p["texte"], c["attendu"]) for p in choisir_passages(c["question"], [doc]))
                  for c in presents)
    print(f"Passage attendu retrouvé : {trouves}/{len(presents)}")
    if not llm:
        return
    justes = cites = exactes = refus = 0
    debut = time.time()
    for c in cas:
        passages = choisir_passages(c["question"], [doc])
        reponse = await repondre(c["question"], passages)
        print(f"- {c['question']}\n  attendu : {c['attendu']}\n  réponse : {reponse}", flush=True)
        if c["attendu"]:
            justes += contient(reponse, c["attendu"])
            numeros = [int(n) for n in re.findall(r"\d+", " ".join(re.findall(r"\[([\d\s,]+)\]", reponse)))]
            cites += bool(numeros)
            exactes += any(contient(passages[n - 1]["texte"], c["attendu"]) for n in numeros if 0 < n <= len(passages))
        else:
            refus += contient(reponse, REFUS)
    print(f"Réponses contenant l'attendu : {justes}/{len(presents)}")
    print(f"Réponses avec source citée : {cites}/{len(presents)}")
    print(f"Passage cité contenant bien la réponse : {exactes}/{len(presents)}")
    print(f"Refus sur question hors document : {refus}/{len(absents)}")
    print(f"Temps moyen : {(time.time() - debut) / len(cas):.1f} s")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--llm", action="store_true")
    asyncio.run(main(a.parse_args().llm))
