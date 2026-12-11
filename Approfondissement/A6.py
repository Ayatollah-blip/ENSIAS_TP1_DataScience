import pandas as pd
import matplotlib.pyplot as plt

dh = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/hour.csv")

# Moyenne de cnt par heure, une colonne par valeur de workingday
moy_hr = dh.groupby(["hr", "workingday"])["cnt"].mean().unstack()
moy_hr.columns = ["Jours non travaillés", "Jours ouvrés"]
print(moy_hr.round(1))

ax = moy_hr.plot(figsize=(10, 5), marker="o")
ax.set_xticks(range(24))
ax.set_xlabel("Heure (hr)")
ax.set_ylabel("Locations moyennes (cnt)")
ax.set_title("Moyenne de cnt par heure selon le type de jour")
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()



