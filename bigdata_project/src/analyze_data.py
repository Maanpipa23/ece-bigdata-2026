import pandas as pd
from pathlib import Path

INPUT = "bigdata_project/data/processed/energy_consumption_clean.csv"
OUTPUT = Path("bigdata_project/data/processed")
df = pd.read_csv(INPUT)

df.groupby("building_type")["consumption_kwh"].mean().round(2).reset_index().to_csv(
    OUTPUT / "consumption_by_type.csv", index=False
)

df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
df.groupby("hour")["consumption_kwh"].mean().round(2).reset_index().to_csv(
    OUTPUT / "consumption_by_hour.csv", index=False
)

df.groupby("building_type")["temperature_c"].corr(
    df.groupby("building_type")["consumption_kwh"].transform(lambda x: x)
) if False else None

df[["temperature_c", "consumption_kwh"]].corr().to_csv(
    OUTPUT / "temperature_correlation.csv"
)

print("3 fichiers de résultats créés dans", OUTPUT)
