import pandas as pd

INPUT = "bigdata_project/data/raw/energy_consumption.csv"
OUTPUT = "bigdata_project/data/processed/energy_consumption_clean.csv"

df = pd.read_csv(INPUT)
initial = len(df)

df = df.drop_duplicates()
df = df[df["consumption_kwh"] >= 0].copy()
mean_temp = df["temperature_c"].mean()
df["temperature_c"] = df["temperature_c"].fillna(mean_temp)

df.to_csv(OUTPUT, index=False)

print(f"Lignes initiales : {initial}")
print(f"Lignes nettoyées : {len(df)}")
print(f"Lignes supprimées : {initial - len(df)}")
print(f"Température moyenne utilisée : {mean_temp:.2f} °C")
print("\nRépartition par type :")
print(df.groupby("building_type").size())
print(f"\nFichier créé : {OUTPUT}")
