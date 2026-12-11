import pandas as pd


AQ = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/AirQualityUCI.csv", sep =";", decimal= ",")

print(AQ[["CO(GT)","NO2(GT)","T","RH"]].describe().round(1))

print((AQ == -200).sum())
