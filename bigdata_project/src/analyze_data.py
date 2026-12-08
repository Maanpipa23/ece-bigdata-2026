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

def save_result(data, name):
    data.coalesce(1).write.mode("overwrite").option("header", True).csv(str(OUTPUT / name))

# 1. Consommation moyenne par type de bâtiment
by_type = (
    df.groupBy("building_type")
    .agg(F.round(F.avg("consumption_kwh"), 2).alias("consumption_kwh"))
)
by_type.show()
save_result(by_type, "consumption_by_type")

# 2. Consommation moyenne par heure
by_hour = (
    df.withColumn("hour", F.hour("timestamp"))
    .groupBy("hour")
    .agg(F.round(F.avg("consumption_kwh"), 2).alias("consumption_kwh"))
    .orderBy("hour")
)
by_hour.show(24)
save_result(by_hour, "consumption_by_hour")

# 3. Consommation moyenne par type de jour
by_day_type = (
    df.groupBy("day_type")
    .agg(F.round(F.avg("consumption_kwh"), 2).alias("consumption_kwh"))
)
by_day_type.show()
save_result(by_day_type, "consumption_by_day_type")

# 4. Consommation moyenne par jour de la semaine
by_weekday = (
    df.withColumn("weekday", F.date_format("timestamp", "EEEE"))
    .groupBy("weekday")
    .agg(F.round(F.avg("consumption_kwh"), 2).alias("consumption_kwh"))
    .orderBy(F.min(F.dayofweek("timestamp")))
)
by_weekday.show()
save_result(by_weekday, "consumption_by_weekday")

# 5. Corrélation entre température et consommation
correlation = df.stat.corr("temperature_c", "consumption_kwh")
print(f"Corrélation température / consommation : {correlation:.3f}")

correlation_df = spark.createDataFrame(
    [("temperature_c", "consumption_kwh", correlation)],
    ["variable_1", "variable_2", "correlation"]
)
save_result(correlation_df, "temperature_correlation")

print("Les cinq analyses Spark ont été enregistrées dans", OUTPUT)

spark.stop()
