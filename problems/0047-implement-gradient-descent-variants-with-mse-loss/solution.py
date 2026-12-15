import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    for _ in range(n_epochs):
        if method=='batch':
            g=2/len(y)*np.transpose(X)@(X@weights-y)
            weights-=learning_rate*g
        elif method=='stochastic':
            for unit in range(len(y)):
                g=2*np.transpose(X[unit])*(X[unit]@weights-y[unit])
                weights-=learning_rate*g
        elif method=='mini_batch':
            for section in range(0,len(y),batch_size):
                sectX=X[section:section+batch_size]
                sectY=y[section:section+batch_size]
                g=2/len(sectY)*np.transpose(sectX)@(sectX@weights-sectY)
                weights-=learning_rate*g
    return weights
