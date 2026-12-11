

import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date

df["saison"] = df["season"].map({1: "hiver", 2:"printemps", 3:"été", 4:"automne"})
df["temp_c"] = df["temp"] * 41


print("\n==========")
print("==========")
print("=== Q11 ===")
print("==========")
print("==========\n")

print(df.groupby("saison")["cnt"].mean().round(0))

print("\n==========")
print("==========")
print("=== Q12 ===")
print("==========")
print("==========\n")

df.plot.scatter(x="temp_c", y="cnt", alpha=0.5, title="temperature in celsius to the count of total rentale bikes")
plt.show()
