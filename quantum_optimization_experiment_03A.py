from classiq import *

@qfunc
def main(res: Output[QArray[QBit, 1]]):
    allocate(res)

    # Two consecutive Hadamard gates
    H(res[0])
    H(res[0])


print("CIRCUIT A: TWO HADAMARD GATES")

qprog = synthesize(main)
metrics = get_circuit_metrics(qprog)

print("Width:", metrics.width)
print("Depth:", metrics.depth)
print("Gate counts:", metrics.count_ops)