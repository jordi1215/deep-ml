import math
import numpy as np

def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    scores = np.array(scores)
    shifted = scores - np.max(scores)
    exps = np.exp(shifted)
    return exps / np.sum(exps)

