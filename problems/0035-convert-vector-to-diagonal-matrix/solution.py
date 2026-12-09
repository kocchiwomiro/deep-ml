import numpy as np

def make_diagonal(x):
    result=[]
    for i in range(len(x)):
        row=[0]*len(x)
        row[i]=x[i]
        result.append(row)
    return result