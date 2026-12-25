import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    res = 0
    for x in chances:
        if x != 0:
            res += math.log2(1/x) * x
    return res
