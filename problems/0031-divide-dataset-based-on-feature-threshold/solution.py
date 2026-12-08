import numpy as np

def divide_on_feature(X, feature_i, threshold):
    result=[]
    yes=[]
    no=[]
    for row in range(len(X)):
        if X[row][feature_i]>=threshold:
            yes.append(X[row])
        else:
            no.append(X[row])
    result.append(yes)
    result.append(no)
    return result