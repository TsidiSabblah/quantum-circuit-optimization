from classiq import *

# ==========================================
# CIRCUIT A: TWO CONSECUTIVE X GATES
# ==========================================

@qfunc
def circuit_a():
    x = QArray("x", QBit, 1)
    allocate(x)
    X(x[0])
    X(x[0])


# ==========================================
# CIRCUIT B: IDENTITY OPERATION
# ==========================================

@qfunc
def circuit_b():
    x = QArray("x", QBit, 1)
    allocate(x)


# ==========================================
# ENTRY POINT A
# ==========================================

@qfunc
def main():
    circuit_a()


print("\nCIRCUIT A: TWO X GATES")
qprog_a = synthesize(main)
metrics_a = get_circuit_metrics(qprog_a)

print("Width:", metrics_a.width)
print("Depth:", metrics_a.depth)
print("Gate counts:", metrics_a.count_ops)


# ==========================================
# ENTRY POINT B
# ==========================================

@qfunc
def main():
    circuit_b()


print("\nCIRCUIT B: IDENTITY")
qprog_b = synthesize(main)
metrics_b = get_circuit_metrics(qprog_b)

print("Width:", metrics_b.width)
print("Depth:", metrics_b.depth)
print("Gate counts:", metrics_b.count_ops)