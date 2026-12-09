import numpy as np

def accuracy_score(y_true, y_pred):
    correct=0
    for count in range(len(y_true)):
        if y_true[count]==y_pred[count]:
            correct+=1
    return correct/len(y_pred)