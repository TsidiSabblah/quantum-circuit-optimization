import csv
import numpy as np

# ==================================================
# QUANTUM CIRCUIT OPTIMIZATION
# CONSOLIDATED ANALYSIS
# ==================================================

# Classiq measurements obtained from Experiments 02–06
experiments = [
    {
        "Identity": "X × X = I",
        "Original Circuit": "X-X",
        "Simplified Circuit": "Identity",
        "Original Gates": 2,
        "Simplified Gates": 0,
        "Original Depth": 2,
        "Simplified Depth": 0
    },
    {
        "Identity": "H × H = I",
        "Original Circuit": "H-H",
        "Simplified Circuit": "Identity",
        "Original Gates": 2,
        "Simplified Gates": 0,
        "Original Depth": 2,
        "Simplified Depth": 0
    },
    {
        "Identity": "H × X × H = Z",
        "Original Circuit": "H-X-H",
        "Simplified Circuit": "Z",
        "Original Gates": 3,
        "Simplified Gates": 1,
        "Original Depth": 3,
        "Simplified Depth": 1
    }
]

# ==================================================
# QUANTUM GATE MATRICES
# ==================================================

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

I = np.eye(2)

# ==================================================
# MATHEMATICAL EQUIVALENCE VERIFICATION
# ==================================================

verification = [
    np.allclose(X @ X, I),
    np.allclose(H @ H, I),
    np.allclose(H @ X @ H, Z)
]

# ==================================================
# RESOURCE REDUCTION CALCULATIONS
# ==================================================

for index, experiment in enumerate(experiments):

    original_gates = experiment["Original Gates"]
    simplified_gates = experiment["Simplified Gates"]

    original_depth = experiment["Original Depth"]
    simplified_depth = experiment["Simplified Depth"]

    experiment["Gate Reduction (%)"] = (
        (original_gates - simplified_gates)
        / original_gates * 100
    )

    experiment["Depth Reduction (%)"] = (
        (original_depth - simplified_depth)
        / original_depth * 100
    )

    experiment["Equivalence Verified"] = bool(
        verification[index]
    )

# ==================================================
# DISPLAY CONSOLIDATED RESULTS
# ==================================================

print("\nQUANTUM CIRCUIT OPTIMIZATION RESULTS")
print("=" * 65)

for experiment in experiments:

    print("\nIdentity:", experiment["Identity"])
    print("Original circuit:", experiment["Original Circuit"])
    print("Simplified circuit:", experiment["Simplified Circuit"])

    print(
        "Gate count:",
        experiment["Original Gates"],
        "->",
        experiment["Simplified Gates"]
    )

    print(
        "Depth:",
        experiment["Original Depth"],
        "->",
        experiment["Simplified Depth"]
    )

    print(
        "Gate reduction:",
        f'{experiment["Gate Reduction (%)"]:.2f}%'
    )

    print(
        "Depth reduction:",
        f'{experiment["Depth Reduction (%)"]:.2f}%'
    )

    print(
        "Mathematical equivalence:",
        experiment["Equivalence Verified"]
    )

# ==================================================
# EXPORT CSV
# ==================================================

csv_filename = "quantum_optimization_results.csv"

with open(csv_filename, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=experiments[0].keys()
    )

    writer.writeheader()
    writer.writerows(experiments)

# ==================================================
# GENERATE TECHNICAL REPORT
# ==================================================

report_filename = "quantum_optimization_report.txt"

with open(report_filename, "w") as file:

    file.write("QUANTUM CIRCUIT OPTIMIZATION REPORT\n")
    file.write("=" * 50 + "\n\n")

    file.write("1. OBJECTIVE\n")
    file.write(
        "Investigate resource reduction through manual "
        "quantum circuit simplification.\n\n"
    )

    file.write("2. METHODOLOGY\n")
    file.write(
        "Original circuits were synthesized using Classiq.\n"
    )
    file.write(
        "Simplified circuits were constructed manually "
        "using known quantum gate identities.\n"
    )
    file.write(
        "Unitary equivalence was independently verified "
        "using NumPy matrix calculations.\n\n"
    )

    file.write("3. EXPERIMENTAL RESULTS\n\n")

    for experiment in experiments:

        file.write(experiment["Identity"] + "\n")

        file.write(
            f'Gate count: {experiment["Original Gates"]} '
            f'-> {experiment["Simplified Gates"]}\n'
        )

        file.write(
            f'Depth: {experiment["Original Depth"]} '
            f'-> {experiment["Simplified Depth"]}\n'
        )

        file.write(
            f'Gate reduction: '
            f'{experiment["Gate Reduction (%)"]:.2f}%\n'
        )

        file.write(
            f'Depth reduction: '
            f'{experiment["Depth Reduction (%)"]:.2f}%\n'
        )

        file.write(
            f'Equivalence verified: '
            f'{experiment["Equivalence Verified"]}\n\n'
        )

    file.write("4. CONCLUSION\n")
    file.write(
        "All three tested gate identities were mathematically "
        "verified. Manual simplification reduced the measured "
        "gate count and circuit depth in each experiment.\n\n"
    )

    file.write("5. LIMITATIONS\n")
    file.write(
        "The simplified circuits were manually constructed. "
        "Automatic optimization by Classiq was not demonstrated.\n"
    )

    file.write(
        "The results concern three small, single-qubit circuits "
        "and should not be generalized to larger circuits.\n"
    )

print("\n" + "=" * 65)
print("ANALYSIS COMPLETED SUCCESSFULLY")
print("CSV:", csv_filename)
print("Report:", report_filename)

if all(verification):
    print("All three mathematical equivalence tests passed.")
else:
    print("WARNING: One or more equivalence tests failed.")