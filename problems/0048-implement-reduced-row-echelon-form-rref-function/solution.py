import numpy as np

def rref(matrix):
    matrix=matrix.astype(float)
    starter=0
    for col in range(len(matrix)):
        largest=np.argmax(np.abs(matrix[starter:,col].astype(int)))+starter
        if matrix[largest][col]==0:
            continue
        matrix[[starter,largest]]=matrix[[largest,starter]]
        matrix[starter]/=matrix[starter][col]
        for row in range(len(matrix)):
            if row!=starter:
                matrix[row]-=matrix[starter]*matrix[row][col]
        starter+=1
    return matrix
