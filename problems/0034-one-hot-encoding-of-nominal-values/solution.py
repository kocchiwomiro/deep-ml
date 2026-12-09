import numpy as np

def to_categorical(x, n_col=None):
    if n_col==None:
        n_col=max(x)+1
    result=[]
    for value in x:
        row=[0]*n_col
        row[value]=1
        result.append(row)
    return np.array(result)