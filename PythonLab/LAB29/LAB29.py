
import pandas as pd

df = pd.read_csv("salesdata.csv")
print(df)
print("Shape:", df.shape)
print(df.head())

min_amt = float(input("Enter minimum amount: "))
result = df[df["Amount"] >= min_amt]
print(result)
print("Count:", len(result))

city = input("Enter city: ")
result2 = df[(df["City"] == city) & (df["Amount"] >= min_amt)]
print(result2)
print("Count:", len(result2))
