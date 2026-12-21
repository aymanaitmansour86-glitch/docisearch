from docusearch.recherche import bm25, choisir_passages, decouper, mots


def test_mots_sans_accents_ni_mots_vides():
    assert mots("Quelle est la durée du congé ?") == ["duree", "conge"]


def test_decoupage_avec_recouvrement():
    passages = decouper([(1, " ".join(f"m{i}" for i in range(400)))])
    assert len(passages) == 3
    assert passages[1]["texte"].startswith("m140 ")


def test_bm25_classe_le_bon_passage_en_premier():
    passages = decouper([(1, "le loyer mensuel"), (2, "la garantie du matériel")])
    scores = bm25("garantie", passages)
    assert scores[1] > scores[0]


def test_document_court_envoye_en_entier():
    doc = {"name": "a.txt", "passages": decouper([(None, "un texte court")])}
    assert len(choisir_passages("question", [doc])) == 1
