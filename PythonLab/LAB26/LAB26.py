import numpy as np

print("IMAGE DATA PROCESSING TOOL")
print("Name: Rajveer Minhas | Roll No: 2610997499")

# 1. Pixel grid
image = np.arange(10, 170, 10).reshape(4, 4)
print("\nOriginal 4x4 Pixel Grid:\n", image)
print("Shape     :", image.shape)
print("Dimensions:", image.ndim)

# 2. Indexing
print("\nTop-left pixel [0, 0]    :", image[0, 0])
print("Bottom-right [-1, -1]    :", image[-1, -1])

row = int(input("Enter row index (0-3): "))
col = int(input("Enter column index (0-3): "))
if 0 <= row <= 3 and 0 <= col <= 3:
    print("Pixel value:", image[row, col])
else:
    print("Index out of bounds")

c = int(input("Enter column index (0-3) to extract: "))
if 0 <= c <= 3:
    print("Column pixels:", image[:, c])
else:
    print("Index out of bounds")

# 3. Cropping
crop = image[0:2, 0:2].copy()
print("\nCropped 2x2 Region:\n", crop)
value = int(input("Enter brightness value to add: "))
print("Brightened Crop:\n", crop + value)
print("Original Image (unchanged):\n", image)

# 4. Reshape, transpose, flatten
print("\nReshaped (2x8):\n", image.reshape(2, 8))
print("Transposed:\n", image.T)
flat = image.flatten()
print("Flattened:", flat)
print("Flattened Shape:", flat.shape)
