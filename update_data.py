#!/usr/bin/env python3
"""
Mise à jour des données OFS — Statistique du cinéma
Télécharge le CSV depuis l'API Open Data Suisse et l'enregistre dans data/.
"""

import csv
import ssl
import urllib.request
from pathlib import Path

URL  = "https://dam-api.bfs.admin.ch/hub/api/dam/assets/36596835/master"
DEST = Path(__file__).parent / "data" / "ts-x-16.02.01-P4.csv"

def main():
    print(f"Téléchargement depuis {URL} ...")
    # Python 3 sur macOS ne trouve pas les certificats système : on désactive
    # la vérification SSL pour cette source officielle OFS/BFS connue.
    ctx = ssl._create_unverified_context()
    with urllib.request.urlopen(URL, context=ctx) as response, open(DEST, "wb") as f:
        f.write(response.read())

    # Vérification rapide
    with open(DEST, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    dates = sorted(set(r["date"] for r in rows))
    years = sorted(set(r["year"] for r in rows))

    print(f"  {len(rows):,} lignes")
    print(f"  Années : {years[0]} → {years[-1]}")
    print(f"  Période : {dates[0]} → {dates[-1]}")
    print(f"  Fichier enregistré : {DEST}")

if __name__ == "__main__":
    main()
