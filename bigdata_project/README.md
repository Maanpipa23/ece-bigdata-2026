# Projet Big Data – Consommation énergétique

## Auteur
Pierre Saguin 

## Prérequis
- Environnement Onyxia avec Python et PySpark
- Apache Spark 4.1.1
- AWS CLI configuré avec les identifiants temporaires Onyxia
- Accès au bucket S3 `user-p-saguin-ece`

## Dataset
- Nom : Energy Consumption – dataset synthétique
- Source : génération personnelle avec `src/generate_data.py` (seed 42)
- URL externe : non applicable
- Licence : non applicable (données synthétiques)
- Période : du 01/01/2026 au 31/03/2026
- Date de génération : 08/12/2026
- Taille : environ 2,4 Mo ; 43 250 lignes initiales
- Schéma : timestamp, building_id, building_type, consumption_kwh, temperature_c, occupancy_rate, day_type.

## Problématique
Comment le type de bâtiment, l'heure de la journée, le jour de la semaine et la température extérieure influencent-ils la consommation électrique ? L'étude compare les consommations moyennes selon ces facteurs et mesure la corrélation entre température et consommation.

## Stockage S3
Bucket : `s3://user-p-saguin-ece/`
- Raw : `s3://user-p-saguin-ece/raw/energy_consumption.csv`
- Données nettoyées : `s3://user-p-saguin-ece/processed/spark_clean/`
- Analyses : `s3://user-p-saguin-ece/processed/analysis_spark/`

Endpoint : `https://s3.seaweedfs.adm.adaltas.cloud/`

## Reproduction
Depuis la racine du dépôt :
1. Générer les données : `python bigdata_project/src/generate_data.py`
2. Nettoyer avec Spark : `/usr/local/lib/spark/bin/spark-submit bigdata_project/src/clean_data.py`
3. Analyser avec Spark : `/usr/local/lib/spark/bin/spark-submit bigdata_project/src/analyze_data.py`
4. Envoyer les résultats sur S3 :
   `aws s3 sync bigdata_project/data/processed/analysis/ s3://user-p-saguin-ece/processed/analysis_spark/ --endpoint-url https://s3.seaweedfs.adm.adaltas.cloud/`
5. Vérifier les fichiers : `aws s3 ls s3://user-p-saguin-ece/ --recursive --endpoint-url https://s3.seaweedfs.adm.adaltas.cloud/`

Pour redémarrer le pipeline, relancer les étapes 1 à 3 dans l’ordre depuis la racine du dépôt.
Les identifiants AWS temporaires doivent être renouvelés depuis Onyxia si la session expire. Ne jamais les versionner dans Git.

## Résultats principaux
- 43 250 lignes initiales, 43 170 après nettoyage.
- 80 lignes supprimées ; températures manquantes imputées par la moyenne (12,25 °C).
- Consommation moyenne : retail 80,56 kWh ; office 53,45 ; school 38,24 ; residential 27,10.
- Consommation moyenne en semaine : 54,63 kWh ; week-end : 38,05 kWh.
- Corrélation température-consommation : -0,143 (faible corrélation négative, sans preuve de causalité).

## Dépôt et preuves
Code et historique Git : https://github.com/Maanpipa23/ece-bigdata-2026
Captures d'exécution et de vérification : `evidence/`
