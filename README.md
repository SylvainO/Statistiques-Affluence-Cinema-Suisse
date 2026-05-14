# Cinéma en Suisse : affluence et origines (2022–2025)

Visualisation de l'évolution de la fréquentation cinématographique en Suisse depuis 2022. Met en avant le recul de la part de marché américaine (−12,5 pts) au profit des productions européennes et suisses, et présente les indicateurs clés d'activité du parc cinématographique suisse.

## Source des données

**Office fédéral de la statistique (OFS/BFS)** — [Statistique du cinéma — Résultats par semaine cinématographique](https://opendata.swiss/fr/dataset/kinostatistik-ergebnisse-nach-kinowochen)  
Open Data Suisse · Données hebdomadaires, périmètre : tous les films, toutes origines

## Mise à jour des données

```bash
python3 update_data.py
```

Télécharge la dernière version du CSV depuis l'API Open Data Suisse et l'enregistre dans `data/`.

## Technos

- HTML / CSS / JavaScript
- [Chart.js 4.4](https://www.chartjs.org/)
