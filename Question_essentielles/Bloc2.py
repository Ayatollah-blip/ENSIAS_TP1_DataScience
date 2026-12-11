import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date




print("\n==========")
print("==========")
print("=== Q3 ===")
print("==========")
print("==========\n")

df["temp_c"] = df["temp"] * 41
print(df["temp_c"].min(),df["temp_c"].max(),df["temp_c"].mean())

print("\n==========")
print("==========")
print("=== Q4 ===")
print("==========")
print("==========\n")
df["hum_pct"] = df["hum"] * 100
print(df[["temp_c","hum_pct","cnt"]].describe().round(1))
nbr_hum = df[df["hum_pct"]== 0]
print(f'nombre des lignes avec humidité 0 est {len(nbr_hum)}\n')

#print(df[["temp_c","hum_pct","cnt"]].describe())
print("\n==========")
print("==========")
print("=== Q5 ===")
print("==========")
print("==========\n")

df["saison"] = df["season"].map({1: "hiver", 2:"printemps", 3:"été", 4:"automne"})
print(df["saison"].value_counts())
print("\n====== head ======\n")
print(df[["dteday", "season", "saison"]].head())
print("\n====== tail ======\n")
print(df[["dteday", "season","saison"]].tail())
