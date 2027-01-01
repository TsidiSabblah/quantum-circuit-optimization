from classiq import *

@qfunc
def main(res: Output[QArray[QBit, 1]]):
    allocate(res)

print("CIRCUIT B: IDENTITY")

qprog = synthesize(main)
metrics = get_circuit_metrics(qprog)

print("Width:", metrics.width)
print("Depth:", metrics.depth)
print("Gate counts:", metrics.count_ops)