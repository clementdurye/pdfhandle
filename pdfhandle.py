#!/usr/bin/env python3
"""Extraction et fusion de PDF. Installation : python -m pip install pypdf

pdfhandle/
    pdfhandle.py
    extract/  -> y déposer le PDF à découper ; les extraits y sont créés
    fusion/   -> y déposer les PDF à réunir ; le résultat y est créé
"""
import re
from pathlib import Path

from pypdf import PdfReader, PdfWriter

RACINE = Path(__file__).resolve().parent
EXTRACT = RACINE / "extract"
FUSION = RACINE / "fusion"


def ordre_naturel(chemin):
    """Classe cours2 avant cours10."""
    return [int(m) if m.isdigit() else m.lower()
            for m in re.split(r"(\d+)", chemin.name)]


def lister(dossier, marque):
    """PDF du dossier, sans les résultats déjà créés par le script."""
    return sorted((f for f in dossier.iterdir()
                   if f.suffix.lower() == ".pdf" and marque not in f.stem),
                  key=ordre_naturel)


def nom_libre(dossier, base):
    """Évite d'écraser un résultat précédent."""
    chemin, n = dossier / f"{base}.pdf", 2
    while chemin.exists():
        chemin, n = dossier / f"{base}_{n}.pdf", n + 1
    return chemin


def lire_pages(texte, total):
    pages = []
    for morceau in texte.split(","):
        if not morceau.strip():
            continue
        debut, tiret, fin = morceau.partition("-")
        debut = int(debut)
        fin = int(fin) if tiret else debut
        if not 1 <= debut <= fin <= total:
            raise ValueError(f"plage '{morceau.strip()}' impossible "
                             f"(le PDF a {total} pages)")
        pages.extend(range(debut, fin + 1))
    if not pages:
        raise ValueError("aucune page indiquée")
    return pages


def extraire():
    pdfs = lister(EXTRACT, "_extrait")
    if not pdfs:
        print(f"Déposez un PDF dans {EXTRACT}")
        return
    for i, f in enumerate(pdfs, 1):
        print(f"  {i}. {f.name}")
    choix = 1
    if len(pdfs) > 1:
        choix = int(input("Numéro du PDF : "))
        if not 1 <= choix <= len(pdfs):
            raise ValueError("ce numéro n'est pas dans la liste")
    source = pdfs[choix - 1]
    lecteur = PdfReader(source)
    texte = input(f"Pages à extraire sur {len(lecteur.pages)} (ex. 1-5, 8) : ")
    ecrivain = PdfWriter()
    for p in lire_pages(texte, len(lecteur.pages)):
        ecrivain.add_page(lecteur.pages[p - 1])
    sortie = nom_libre(EXTRACT, f"{source.stem}_extrait")
    ecrivain.write(sortie)
    print(f"Créé : {sortie}")


def fusionner():
    pdfs = lister(FUSION, "resultat_fusion")
    if len(pdfs) < 2:
        print(f"Déposez au moins deux PDF dans {FUSION}")
        return
    for i, f in enumerate(pdfs, 1):
        print(f"  {i}. {f.name}")
    texte = input("Ordre (ex. 3,1,2) ou Entrée pour garder celui-ci : ")
    if texte.strip():
        numeros = [int(n) for n in re.findall(r"\d+", texte)]
        if not numeros or any(not 1 <= n <= len(pdfs) for n in numeros):
            raise ValueError("un numéro n'est pas dans la liste")
        pdfs = [pdfs[n - 1] for n in numeros]
    ecrivain = PdfWriter()
    for f in pdfs:
        print(f"  + {f.name}")
        ecrivain.append(f)
    sortie = nom_libre(FUSION, "resultat_fusion")
    ecrivain.write(sortie)
    print(f"Créé : {sortie}")


def main():
    EXTRACT.mkdir(exist_ok=True)
    FUSION.mkdir(exist_ok=True)
    choix = input("1 = extraire des pages, 2 = fusionner : ").strip()
    try:
        if choix == "1":
            extraire()
        elif choix == "2":
            fusionner()
        else:
            print("Tapez 1 ou 2.")
    except Exception as erreur:
        print(f"Erreur : {erreur}")


if __name__ == "__main__":
    main()
