import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date

df["temp_c"] = df["temp"] * 41
df["saison"] = df["season"].map({1: "hiver", 2:"printemps", 3:"été", 4:"automne"})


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
