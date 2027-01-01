from classiq import *

# ==========================================
# QUANTUM CIRCUIT OPTIMIZATION - EXPERIMENT 1
# Testing redundant quantum gates
# ==========================================

@qfunc
def main(res: Output[QArray[QBit, 1]]):

    allocate(res)

    # Two consecutive X gates
    X(res[0])
    X(res[0])


# ==========================================
# SYNTHESIS AND RESOURCE ANALYSIS
# ==========================================

print("Synthesizing redundant X-gate circuit...")

qprog = synthesize(main)

print("Synthesis completed successfully.")

metrics = get_circuit_metrics(qprog)

print("\nCIRCUIT RESOURCE METRICS")
print("------------------------")
print("Width:", metrics.width)
print("Depth:", metrics.depth)
print("Gate counts:", metrics.count_ops)

print("\nQuantum circuit analysis completed.")