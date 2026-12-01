# Analyse Big Data de la consommation énergétique

## Objectif
Étudier l'influence du type de bâtiment, de l'heure, du jour de la semaine et de la température extérieure sur la consommation électrique.

## Données
Jeu de données synthétique : 20 bâtiments, 4 catégories et 90 jours de mesures horaires.

Fichier brut : `bigdata_project/data/raw/energy_consumption.csv`

## Technologies
- Python et PySpark
- Apache Spark
- Stockage objet S3
- AWS CLI
- Git et GitHub
- Onyxia

## Nettoyage des données
Script : `bigdata_project/src/clean_data.py`

- 43 250 lignes initiales
- 43 170 lignes après nettoyage
- 80 lignes supprimées
- Température moyenne imputée : 12,25 °C

Commande :
`/usr/local/lib/spark/bin/spark-submit bigdata_project/src/clean_data.py`

## Analyses Spark
Script : `bigdata_project/src/analyze_data.py`

Consommation moyenne par type (kWh) :

| Bâtiment | Moyenne |
|---|---:|
| Office | 53,45 |
| Residential | 27,10 |
| School | 38,24 |
| Retail | 80,56 |

Corrélation température-consommation : -0,143 (relation négative faible).

## Stockage S3
Bucket : `user-p-saguin-ece`

- `raw/energy_consumption.csv`
- `processed/spark_clean/`
- `processed/analysis_spark/`

Endpoint : `https://s3.seaweedfs.adm.adaltas.cloud/`

## Dépôt
https://github.com/Maanpipa23/ece-bigdata-2026
