import numpy as np

# ==========================================
# QUANTUM CIRCUIT EQUIVALENCE VERIFICATION
# ==========================================

# Pauli-X gate
X = np.array([
    [0, 1],
    [1, 0]
])

# Hadamard gate
H = (1 / np.sqrt(2)) * np.array([
    [1,  1],
    [1, -1]
])

# Identity operation
I = np.eye(2)


# ==========================================
# TEST 1: X GATE APPLIED TWICE
# ==========================================

print("\nTEST 1: X followed by X")

X_original = X @ X
X_simplified = I

print("Original circuit matrix:")
print(X_original)

print("\nSimplified circuit matrix:")
print(X_simplified)

print("\nEquivalent:", np.allclose(X_original, X_simplified))


# ==========================================
# TEST 2: H GATE APPLIED TWICE
# ==========================================

print("\nTEST 2: H followed by H")

H_original = H @ H
H_simplified = I

print("Original circuit matrix:")
print(H_original)

print("\nSimplified circuit matrix:")
print(H_simplified)

print("\nEquivalent:", np.allclose(H_original, H_simplified))


# ==========================================
# FINAL VERIFICATION
# ==========================================

print("\nFINAL RESULT")

if (np.allclose(X_original, X_simplified)
        and np.allclose(H_original, H_simplified)):
    print("Both circuit identities are mathematically verified.")
else:
    print("One or more equivalence tests failed.")