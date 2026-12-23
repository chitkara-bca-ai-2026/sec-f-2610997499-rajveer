
import pandas as pd

df = pd.read_csv("campus_sales.csv")
print(df.to_string(index=False))

for col in ["Units_Sold", "Revenue"]:
    print(col, "Mean:", df[col].mean(), "Max:", df[col].max(), "Min:", df[col].min())

col = input("Select column (Units_Sold / Revenue): ")

print("Mean:", df[col].mean())
print("Max:", df[col].max())
print("Min:", df[col].min())

print("\nHighest record:")
print(df.loc[df[col].idxmax()])

print("\nLowest record:")
print(df.loc[df[col].idxmin()])
