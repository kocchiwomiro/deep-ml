import numpy as np
def precision(y_true, y_pred):
    total=0
    true=0
    for num in range(len(y_pred)):
        if y_pred[num]==1:
            total+=1
            if y_true[num]==1:
                true+=1
    if true==0:
        return 0
    return true/total