import numpy as np

def get_random_subsets(X, y, n_subsets, replacements=True):
    result=[]
    if replacements==True:
        sub=len(y)
    else:
        sub=len(y)//2
    for count in range(n_subsets):
        subX=[]
        subY=[]
        index=np.random.choice(len(y),sub,replace=replacements)
        for num in index:
            subX.append(X[num])
            subY.append(y[num])
        result.append((subX,subY))
    return result