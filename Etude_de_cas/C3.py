import pandas as pd


AQ = pd.read_csv("~/Desktop/ENSIAS/DATA_SCIENCE/Lab1/AirQualityUCI.csv", sep =";", decimal= ",")

print(AQ[["CO(GT)","T","RH"]].dtypes)
AQ["Date"] = pd.to_datetime(AQ["Date"], format="%d/%m/%Y")
AQ["weekend"] = AQ["Date"].dt.dayofweek >= 5     

print(AQ["weekend"].dtype)
print(AQ["weekend"].value_counts())    
