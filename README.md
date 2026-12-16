# pdfhandle

Petit script Python pour extraire des pages d'un PDF ou fusionner plusieurs PDF.

## Installation

Il faut Python 3 et la bibliothèque pypdf :

```
python -m pip install pypdf
```

## Utilisation

```
python pdfhandle.py
```

Les dossiers `extract` et `fusion` sont créés au premier lancement.

- **Extraire** : déposer un PDF dans `extract`, choisir `1`, puis indiquer les pages (ex. `1-5, 8`).
- **Fusionner** : déposer au moins deux PDF dans `fusion`, puis choisir `2`. Ils sont réunis par ordre de nom.

Les résultats sont créés dans le même dossier que les fichiers d'origine.
