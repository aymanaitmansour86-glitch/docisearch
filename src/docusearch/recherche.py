"""Découpage en passages et recherche BM25."""
import math
import re
import unicodedata
from collections import Counter

from .config import NB_PASSAGES, TEXTE_COURT

MOTS_VIDES = set("""
le la les un une des du de d l au aux et ou en dans sur pour par avec sans ce cet cette ces
son sa ses leur leurs mon ma mes ton ta tes notre nos votre vos qui que quoi dont ou est sont
a ont etre avoir il elle ils elles on nous vous je tu se ne pas plus y quel quelle quels
quelles comment pourquoi quand combien the of and to in is are what
""".split())


def normaliser(texte):
    texte = unicodedata.normalize("NFD", texte.lower())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")


def mots(texte):
    return [m for m in re.findall(r"[a-z0-9]+", normaliser(texte)) if len(m) > 1 and m not in MOTS_VIDES]


def decouper(pages, taille=180, pas=140):
    passages = []
    for page, texte in pages:
        liste = texte.split()
        for debut in range(0, max(len(liste), 1), pas):
            morceau = " ".join(liste[debut:debut + taille]).strip()
            if morceau:
                passages.append({"page": page, "texte": morceau, "mots": Counter(mots(morceau))})
            if debut + taille >= len(liste):
                break
    return passages


def bm25(question, passages, k1=1.5, b=0.75):
    termes = set(mots(question))
    if not termes or not passages:
        return [0.0] * len(passages)

    n = len(passages)
    longueur_moy = sum(sum(p["mots"].values()) for p in passages) / n
    scores = []
    for p in passages:
        longueur = sum(p["mots"].values())
        score = 0.0
        for t in termes:
            tf = p["mots"].get(t, 0)
            if tf == 0:
                continue
            df = sum(1 for q in passages if t in q["mots"])
            idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
            score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * longueur / longueur_moy))
        scores.append(score)
    return scores


def choisir_passages(question, docs):
    passages = [dict(p, document=d["name"]) for d in docs for p in d["passages"]]
    total = sum(len(p["texte"]) for p in passages)

    if total <= TEXTE_COURT:
        return passages

    scores = bm25(question, passages)
    classes = sorted(range(len(passages)), key=lambda i: scores[i], reverse=True)
    meilleurs = [i for i in classes[:NB_PASSAGES] if scores[i] > 0]

    # question générale ("résume le document") : on prend des passages répartis dans le document
    if not meilleurs:
        pas = max(1, len(passages) // NB_PASSAGES)
        meilleurs = list(range(0, len(passages), pas))[:NB_PASSAGES]

    return [passages[i] for i in sorted(meilleurs)]
