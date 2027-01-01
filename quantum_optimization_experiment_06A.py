from classiq import *

@qfunc
def main(res: Output[QArray[QBit, 1]]):
    allocate(res)

    # Original circuit: H-X-H
    H(res[0])
    X(res[0])
    H(res[0])


print("ORIGINAL CIRCUIT: H-X-H")

qprog = synthesize(main)
metrics = get_circuit_metrics(qprog)

print("Width:", metrics.width)
print("Depth:", metrics.depth)
print("Gate counts:", metrics.count_ops)