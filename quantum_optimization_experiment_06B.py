from classiq import *

@qfunc
def main(res: Output[QArray[QBit, 1]]):
    allocate(res)

    # Simplified equivalent circuit
    Z(res[0])


print("SIMPLIFIED CIRCUIT: Z")

qprog = synthesize(main)
metrics = get_circuit_metrics(qprog)

print("Width:", metrics.width)
print("Depth:", metrics.depth)
print("Gate counts:", metrics.count_ops)