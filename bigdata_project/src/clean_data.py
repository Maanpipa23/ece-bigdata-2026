from pyspark.sql import SparkSession, functions as F

INPUT_PATH = "bigdata_project/data/raw/energy_consumption.csv"
OUTPUT_PATH = "bigdata_project/data/processed/spark_clean"

spark = (
    SparkSession.builder
    .appName("EnergyDataCleaning")
    .master("local[2]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("WARN")

df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(INPUT_PATH)
)

initial_count = df.count()

df = df.dropDuplicates()
df = df.filter(
    F.col("consumption_kwh").isNotNull()
    & (F.col("consumption_kwh") >= 0)
)

mean_temperature = df.select(F.avg("temperature_c")).first()[0]
df = df.fillna({"temperature_c": mean_temperature})

final_count = df.count()

print(f"Lignes initiales : {initial_count}")
print(f"Lignes nettoyées : {final_count}")
print(f"Lignes supprimées : {initial_count - final_count}")
print(f"Température moyenne : {mean_temperature:.2f} °C")

df.groupBy("building_type").count().orderBy("building_type").show()

df.write.mode("overwrite").option("header", True).csv(OUTPUT_PATH)

print(f"Données enregistrées dans : {OUTPUT_PATH}")

spark.stop()
