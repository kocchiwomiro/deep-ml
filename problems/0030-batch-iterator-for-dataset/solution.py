import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    counter=0
    result=[]
    for row in range(len(X)):
        if counter==0:
            if y is not None:
                tup=[]
                second=[]
            first=[]
        first.append(X[row].tolist())
        if y is not None:
            second.append(y[row])
        counter+=1
        if counter==batch_size:
            if y is not None:
                tup.append(first)
                tup.append(second)
                result.append(tup)
            else:
                result.append(first)
            counter=0
    if counter>0:
        if y is not None:
            tup.append(first)
            tup.append(second)
            result.append(tup)
        else:
            result.append(first)
    return result