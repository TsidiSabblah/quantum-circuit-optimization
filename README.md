Quantum Circuit Optimization and Resource Reduction

Project Overview

This project investigates quantum circuit simplification through mathematical gate identities and resource analysis.

Using Classiq for quantum circuit synthesis and Python with NumPy for mathematical verification, the project examines how equivalent quantum circuits can be represented using fewer gates and reduced circuit depth.

The objective is to demonstrate how manual circuit optimization can reduce circuit complexity while preserving the underlying quantum operation.

Objectives

- Construct quantum circuits using Classiq.
- Examine redundant quantum gate sequences.
- Apply known quantum gate identities to simplify circuits.
- Measure circuit width, depth and gate count.
- Verify mathematical equivalence using unitary matrices.
- Quantify resource reductions.

Technologies

- Python
- Classiq Quantum Software Development Platform
- NumPy
- CSV

Experimental Methodology

The experiments followed three main stages:

1. Circuit construction and synthesis: Original quantum circuits were constructed and synthesized using Classiq.
2. Manual simplification: Equivalent, simplified circuits were constructed using established quantum gate identities.
3. Verification and analysis: NumPy was used to compare the unitary matrices, while Classiq synthesis metrics were used to calculate resource reductions.

Experiments and Results

Experiment 1: Pauli-X Identity

Mathematical identity:

X × X = I

Two consecutive Pauli-X gates return a qubit to its original state.

Metric          Original    Simplified
--------------------------------------
Gate count      2           0
Circuit depth   2           0
Circuit width   1           1

Gate reduction: 100%

Depth reduction: 100%

Experiment 2: Hadamard Identity

Mathematical identity:

H × H = I

Applying the Hadamard gate twice produces the identity operation.

Metric          Original    Simplified
--------------------------------------
Gate count      2           0
Circuit depth   2           0
Circuit width   1           1

Gate reduction: 100%

Depth reduction: 100%

Experiment 3: Hadamard Conjugation

Mathematical identity:

H × X × H = Z

Three gates can be replaced by a single Pauli-Z gate while preserving the same unitary operation.

Metric          Original    Simplified
--------------------------------------
Gate count      3           1
Circuit depth   3           1
Circuit width   1           1

Gate reduction: 66.67%

Depth reduction: 66.67%

Consolidated Results

Identity       Original   Simplified   Gate Reduction   Depth Reduction
-------------------------------------------------------------------------
X × X = I      2          0            100%             100%
H × H = I      2          0            100%             100%
H × X × H = Z  3          1            66.67%           66.67%

All three mathematical equivalence tests passed using NumPy unitary matrix comparisons.

Key Findings

1. Redundant quantum gate sequences can be simplified using established mathematical identities.
2. Equivalent circuits can have substantially different gate counts and circuit depths.
3. Mathematical verification is essential to ensure that simplification preserves the intended quantum operation.
4. Resource analysis provides a quantitative way to evaluate circuit simplification.

Project Structure

The repository contains:

- "quantum_optimization_experiment_01.py" — Initial redundant X-gate experiment.
- "quantum_optimization_experiment_02A.py" — Original two-X-gate circuit.
- "quantum_optimization_experiment_02B.py" — Identity circuit comparison.
- "quantum_optimization_experiment_03A.py" — Original two-Hadamard-gate circuit.
- "quantum_optimization_experiment_03B.py" — Hadamard identity comparison.
- "quantum_optimization_experiment_04.py" — Mathematical equivalence verification.
- "quantum_optimization_experiment_05.py" — Initial resource reduction analysis.
- "quantum_optimization_experiment_06A.py" — Original H-X-H circuit.
- "quantum_optimization_experiment_06B.py" — Simplified Z circuit.
- "quantum_optimization_experiment_06C.py" — Mathematical verification of H-X-H = Z.
- "quantum_optimization_analysis.py" — Consolidated analysis.
- "quantum_optimization_results.csv" — Consolidated experimental results.
- "quantum_optimization_report.txt" — Technical report.

Limitations

- The simplified circuits were manually constructed using known quantum gate identities.
- Automatic optimization by Classiq was not demonstrated.
- The experiments involved three small, single-qubit circuit identities.
- Resource measurements represent synthesized logical circuit metrics, not physical quantum hardware performance.
- The results should not be generalized to larger circuits without further experiments.

Conclusion

This project demonstrates the application of mathematical quantum gate identities to circuit simplification, supported by quantum circuit synthesis and independent unitary equivalence verification.

The experiments show that circuit gate count and depth can be reduced while preserving the intended quantum operation.

Author

Tsidi Sabblah

Quantum Computing | Quantum Circuit Analysis | Quantum Machine Learning | Cybersecurity
