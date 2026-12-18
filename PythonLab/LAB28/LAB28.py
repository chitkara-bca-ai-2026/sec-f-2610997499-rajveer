
import pandas as pd

df = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [55000, 48000, 62000, 52000, 46000],
})
print(df.to_string(index=False))

print(df.shape)
print(list(df.columns))
print(df.head(3))

print(df["Salary"].mean())
print(df["Salary"].max())
print(df["Salary"].min())

df["Bonus"] = df["Salary"] * 0.10
print(df.to_string(index=False))

dept = input("Enter Department: ")
print(df[df["Department"] == dept].to_string(index=False))
