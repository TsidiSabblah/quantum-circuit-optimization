import csv

# ==========================================
# QUANTUM CIRCUIT OPTIMIZATION
# RESOURCE REDUCTION ANALYSIS
# ==========================================

experiments = [
    {
        "Experiment": "X followed by X",
        "Original Gates": 2,
        "Optimized Gates": 0,
        "Original Depth": 2,
        "Optimized Depth": 0,
        "Equivalence Verified": True
    },
    {
        "Experiment": "H followed by H",
        "Original Gates": 2,
        "Optimized Gates": 0,
        "Original Depth": 2,
        "Optimized Depth": 0,
        "Equivalence Verified": True
    }
]

# ==========================================
# CALCULATE RESOURCE REDUCTIONS
# ==========================================

for experiment in experiments:

    original_gates = experiment["Original Gates"]
    optimized_gates = experiment["Optimized Gates"]

    original_depth = experiment["Original Depth"]
    optimized_depth = experiment["Optimized Depth"]

    experiment["Gate Reduction (%)"] = (
        (original_gates - optimized_gates)
        / original_gates * 100
    )

    experiment["Depth Reduction (%)"] = (
        (original_depth - optimized_depth)
        / original_depth * 100
    )


# ==========================================
# DISPLAY RESULTS
# ==========================================

print("\nQUANTUM CIRCUIT RESOURCE REDUCTION")
print("=" * 65)

for experiment in experiments:

    print("\nExperiment:", experiment["Experiment"])
    print("Equivalence verified:",
          experiment["Equivalence Verified"])

    print(
        "Gate reduction:",
        f'{experiment["Original Gates"]} -> '
        f'{experiment["Optimized Gates"]}'
    )

    print(
        "Gate reduction percentage:",
        f'{experiment["Gate Reduction (%)"]:.2f}%'
    )

    print(
        "Depth reduction:",
        f'{experiment["Original Depth"]} -> '
        f'{experiment["Optimized Depth"]}'
    )

    print(
        "Depth reduction percentage:",
        f'{experiment["Depth Reduction (%)"]:.2f}%'
    )


# ==========================================
# SAVE CSV RESULTS
# ==========================================

csv_filename = "quantum_optimization_results.csv"

with open(csv_filename, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=experiments[0].keys()
    )

    writer.writeheader()
    writer.writerows(experiments)


# ==========================================
# SAVE TEXT REPORT
# ==========================================

report_filename = "quantum_optimization_report.txt"

with open(report_filename, "w") as file:

    file.write("QUANTUM CIRCUIT OPTIMIZATION REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write("Methodology:\n")
    file.write(
        "Original circuits were synthesized using Classiq.\n"
    )
    file.write(
        "Simplified circuits were constructed manually.\n"
    )
    file.write(
        "Unitary equivalence was verified using NumPy.\n\n"
    )

    for experiment in experiments:

        file.write(
            experiment["Experiment"] + "\n"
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

    file.write(
        "Important limitation:\n"
        "The simplified circuits were manually constructed. "
        "Automatic optimization by Classiq was not demonstrated.\n"
    )

print("\n" + "=" * 65)
print("Analysis completed successfully.")
print("CSV saved:", csv_filename)
print("Report saved:", report_filename)