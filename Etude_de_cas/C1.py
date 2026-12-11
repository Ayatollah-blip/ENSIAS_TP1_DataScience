import pandas as pd


AQ = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/AirQualityUCI.csv", sep =";")

row,column = AQ.shape
print(f'Le fichier contient {row} ligne et {column} colonnes')
print("-------------Head-----------------")
print(AQ.head())
print("-------------Tail-----------------")
print(AQ.tail())
