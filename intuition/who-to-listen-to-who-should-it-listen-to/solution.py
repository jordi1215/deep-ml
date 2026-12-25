import numpy as np

def listen(query, keys):
    # query: what "it" is looking for, [animal, place]
    # keys: one row per word, what each word is, [animal, place]
    # return one share per word: how much "it" listens to it
    query = np.array(query)
    keys = np.array(keys)
    product = np.dot(keys, query)
    return np.exp(product) / np.exp(product).sum()
