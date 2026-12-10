import numpy as np

def calculate_correlation_matrix(X, Y=None):
    result=[]
    if Y is None:
        Y=X
    for c1 in range(len(X[0])):
        val=[]
        for c2 in range(len(Y[0])):
            xMean=np.mean(np.transpose(X)[c1])
            yMean=np.mean(np.transpose(Y)[c2])
            num=0
            denomX=0
            denomY=0
            for row in range(len(X)):
                num+=(X[row][c1]-xMean)*(Y[row][c2]-yMean)
                denomX+=(X[row][c1]-xMean)**2
                denomY+=(Y[row][c2]-yMean)**2
            final=num/(denomX**0.5*denomY**0.5)
            val.append(final)
        result.append(val)
    return result