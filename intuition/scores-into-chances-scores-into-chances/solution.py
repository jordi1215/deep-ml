import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    scores = np.array(scores)
    raise_num = -min(min(scores), 0)
    scaled = scores + raise_num

    
    return np.exp(scaled) / np.sum(np.exp(scaled))

