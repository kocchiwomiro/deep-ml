import numpy as np

def shuffle_data(X, y, seed=None):
    if seed!=None:
        np.random.seed(seed)
    index=np.random.permutation(X.shape[0])
    return (X[index],y[index])