import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    height=len(y_true)
    width=len(w)
    first=0
    second=0
    for row in range(height):
        first+=(y_true[row]-np.dot(np.transpose(X[row]),w))**2
    for column in range(width):
        second+=w[column]**2
    result=first/height+second*alpha
    return result
