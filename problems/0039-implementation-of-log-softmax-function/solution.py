import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    result=[]
    log=np.exp(scores)
    for num in log:
        result.append(np.log(num/sum(log)))
    return result