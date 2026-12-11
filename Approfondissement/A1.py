import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date


df["saison"] = df["season"].map({1: "hiver", 2:"printemps", 3:"été", 4:"automne"})

print(df.groupby(["saison", "weathersit"])["cnt"].mean().unstack())
