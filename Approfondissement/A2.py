import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date



print("------- Progession par an -----------\n")
df["YEAR"] = df["dteday"].dt.year
totale_Year = df.groupby("YEAR")["cnt"].sum()
percent = (((totale_Year.loc[2012] - totale_Year.loc[2011])/totale_Year.loc[2011])*100).round(1)
print(f'une progression de {percent} % entre 2011 et 2012')
print("------- Progession par mois -----------\n")
df["MONTH"] = df["dteday"].dt.month
totale_Month = df.groupby(["MONTH", "YEAR"])["cnt"].sum().unstack()
totale_Month["Pourcentage"] = (((totale_Month[2012] - totale_Month[2011])/totale_Month[2011])*100).round(1)
print(totale_Month)
