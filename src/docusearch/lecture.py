"""Lecture des fichiers PDF, DOCX et TXT, avec OCR des scans."""
import io
import os
import xml.etree.ElementTree as ET
import zipfile

from fastapi import HTTPException
from pypdf import PdfReader

from .config import TESSERACT

try:
    import pytesseract
    from PIL import Image
except ImportError:
    pytesseract = None

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def lire_docx(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            root = ET.fromstring(z.read("word/document.xml"))
    except Exception:
        raise HTTPException(400, "Fichier Word illisible (format .docx uniquement).")

    lignes = []
    for p in root.iter(W + "p"):
        texte = ""
        for el in p.iter():
            if el.tag == W + "t" and el.text:
                texte += el.text
            elif el.tag == W + "tab":
                texte += "\t"
            elif el.tag == W + "br":
                texte += "\n"
        if texte.strip():
            lignes.append(texte.strip())
    return "\n".join(lignes)


def ocr_disponible():
    return pytesseract is not None and os.path.isfile(TESSERACT)


def ocr_page(page):
    """Lit le texte des images d'une page scannée avec Tesseract."""
    pytesseract.pytesseract.tesseract_cmd = TESSERACT
    texte = []
    for image in page.images:
        try:
            img = Image.open(io.BytesIO(image.data))
            texte.append(pytesseract.image_to_string(img, lang="fra+eng"))
        except Exception:
            continue
    return "\n".join(texte)


def lire_fichier(nom, data):
    """Retourne une liste de (numéro de page ou None, texte)."""
    ext = nom.lower().rsplit(".", 1)[-1]

    if ext == "pdf":
        try:
            reader = PdfReader(io.BytesIO(data))
            pages = [(i + 1, page.extract_text() or "") for i, page in enumerate(reader.pages)]
        except Exception:
            raise HTTPException(400, "PDF illisible ou protégé.")

        # pages sans texte : probablement des scans, on tente l'OCR
        vides = [i for i, (_, t) in enumerate(pages) if not t.strip()]
        if vides and ocr_disponible():
            for i in vides:
                pages[i] = (i + 1, ocr_page(reader.pages[i]))

        if not any(t.strip() for _, t in pages):
            if not ocr_disponible():
                raise HTTPException(400, "Ce PDF est un scan. Installez Tesseract OCR pour pouvoir le lire.")
            raise HTTPException(400, "Aucun texte n'a pu être lu dans ce PDF, même avec l'OCR.")
        return pages

    if ext == "docx":
        return [(None, lire_docx(data))]

    if ext == "txt":
        try:
            return [(None, data.decode("utf-8"))]
        except UnicodeDecodeError:
            return [(None, data.decode("latin-1"))]

    raise HTTPException(400, "Format non supporté (PDF, DOCX ou TXT).")
