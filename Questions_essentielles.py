# Bloc 1 — Premiers pas : le tableau
import pandas as pd

df = pd.read_csv("day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date

print("==============================================================================")
print("==============================================================================")
print("============================== BLOC 1 ========================================")
print("==============================================================================")
print("==============================================================================")
print("\n==========")
print("==========")
print("=== Q1 ===")
print("==========")
print("==========\n")
print(f'Nombre de ligne est :{df.shape[0]}\n nombre de colonne{df.shape[1]}', "\n")
print(df.head(0))
print("unr ligne represente les mesures prise pendant la journée")


print("\n==========")
print("==========")
print("=== Q2 ===")
print("==========")
print("==========\n")
print(df.columns, "\n")
df.info()
print(df["cnt"].head(), "\n")   # une colonne : une paire de crochets
print(df[["dteday", "cnt"]].head())    # deux colonnes : deux paires de crochets



print("==============================================================================")
print("==============================================================================")
print("============================== BLOC 2 ========================================")
print("==============================================================================")
print("==============================================================================")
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

print("\n==========")
print("==========")
print("=== Q7 ===")
print("==========")
print("==========\n")


print(df.sort_values("cnt", ascending=False).head(5)[["dteday", "saison", "temp_c", "cnt"]])

print("\n==========")
print("==========")
print("=== Q8 ===")
print("==========")
print("==========\n")

feries = df[df["holiday"] == 1]
autres = df[df["holiday"] == 0]
print(len(feries), feries["cnt"].mean(), autres["cnt"].mean())

print("\n==========")
print("==========")
print("=== Q9 ===")
print("==========")
print("==========\n")

chauds = df[(df["saison"] == "été") & (df["temp_c"] > 30)]
ete = df[df["saison"] == "été"]
print(len(chauds),len(df[df["saison"] == "été"]), chauds["cnt"].mean(), ete["cnt"].mean())

print("\n==========")
print("==========")
print("== Q10 ===")
print("==========")
print("==========\n")

print(df["weathersit"].value_counts())

