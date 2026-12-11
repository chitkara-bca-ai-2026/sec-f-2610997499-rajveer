import numpy as np

print("DATA ANALYSIS & VARIATION TOOL")
print("Name: Rajveer Minhas | Roll No: 2610997499")

n = int(input("How many values do you want to analyze? "))

values = []
for i in range(n):
    values.append(float(input(f"Enter value {i+1}: ")))

data = np.array(values)
mean = np.mean(data)
std = np.std(data)

print("\n--- Dataset Summary ---")
print("Values Entered     :", data)
print("Total Count        :", n)
print(f"Sum                : {np.sum(data):.2f}")
print(f"Mean (Average)     : {mean:.2f}")
print(f"Minimum            : {np.min(data):.2f}")
print(f"Maximum            : {np.max(data):.2f}")

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var)     : {np.var(data):.2f}")
print(f"Std Deviation (std): {std:.2f}")

if std < 10:
    print("Spread Insight     : Low variation (values stay close to the mean).")
else:
    print("Spread Insight     : High variation (values are widely spread out).")

above = data[data > mean]
print("\n--- Values Above Mean ---")
print("Above-Mean Values  :", above)
print("Count Above Mean   :", above.size)
