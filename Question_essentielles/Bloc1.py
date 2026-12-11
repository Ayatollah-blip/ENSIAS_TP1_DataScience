import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date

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
