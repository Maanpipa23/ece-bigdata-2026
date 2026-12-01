from pathlib import Path
from pyspark.sql import SparkSession, functions as F

INPUT = "bigdata_project/data/processed/spark_clean"
OUTPUT = Path("bigdata_project/data/processed/analysis")

spark = (
    SparkSession.builder
    .appName("EnergyDataAnalysis")
    .master("local[2]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("WARN")

df = spark.read.option("header", True).option("inferSchema", True).csv(INPUT)

OUTPUT.mkdir(parents=True, exist_ok=True)

# Consommation moyenne par type de bâtiment
by_type = (
    df.groupBy("building_type")
    .agg(F.round(F.avg("consumption_kwh"), 2).alias("consumption_kwh"))
)
by_type.show()
by_type.coalesce(1).write.mode("overwrite").option("header", True).csv(str(OUTPUT / "consumption_by_type"))

# Consommation moyenne par heure
by_hour = (
    df.withColumn("hour", F.hour("timestamp"))
    .groupBy("hour")
    .agg(F.round(F.avg("consumption_kwh"), 2).alias("consumption_kwh"))
    .orderBy("hour")
)
by_hour.show(24)
by_hour.coalesce(1).write.mode("overwrite").option("header", True).csv(str(OUTPUT / "consumption_by_hour"))

# Corrélation entre température et consommation
correlation = df.stat.corr("temperature_c", "consumption_kwh")
print(f"Corrélation température / consommation : {correlation:.3f}")

spark.createDataFrame(
    [("temperature_c", "consumption_kwh", correlation)],
    ["variable_1", "variable_2", "correlation"]
).coalesce(1).write.mode("overwrite").option("header", True).csv(str(OUTPUT / "temperature_correlation"))

print("Les trois analyses Spark ont été enregistrées dans", OUTPUT)

spark.stop()
