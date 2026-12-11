import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/day.csv", parse_dates=["dteday"])  # parse_dates : lire dteday comme une date

df["cnt_7j"]= df["cnt"].rolling(7).mean()
plt.figure()
plt.plot(df["dteday"], df["cnt"],color = "r", alpha = 0.3, label="Location par jour")
plt.plot(df["dteday"], df["cnt_7j"],color = "g", label="moyenne glissante  par 7 jour")
plt.xlabel("Days")
plt.ylabel("cnt")
plt.title("Les locations suivent un cycle saisonnier et augmentent nettement en 2012")
plt.legend()
plt.show()
