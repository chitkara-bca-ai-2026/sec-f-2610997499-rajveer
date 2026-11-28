
import numpy as np


n = int(input("How many readings do you want to enter? "))

readings_list = []
for i in range(n):
    value = float(input("Enter reading: "))
    readings_list.append(value)

readings = np.array(readings_list)

print("Original Readings:", readings)
print("Dimensions (ndim):", readings.ndim)
print("Shape:", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype):", readings.dtype)

baseline = np.zeros(n)
print("Baseline (Zeros):", baseline)

offset = float(input("Enter adjustment value to add: "))
multiply = float(input("Enter multiplier value to scale: "))

added = readings + offset
scaled = readings * multiply

print("After adding     : ", added)
print("After multiplying: ", scaled)
