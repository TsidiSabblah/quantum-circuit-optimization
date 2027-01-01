import numpy as np

H = np.array([
    [1, 1],
    [1, -1]
]) / np.sqrt(2)

X = np.array([
    [0, 1],
    [1, 0]
])

Z = np.array([
    [1, 0],
    [0, -1]
])

original = H @ X @ H

print("Original H-X-H matrix:")
print(original)

print("\nSimplified Z matrix:")
print(Z)

print("\nEquivalent:", np.allclose(original, Z))