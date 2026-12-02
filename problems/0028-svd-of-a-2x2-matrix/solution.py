import numpy as np

def svd_2x2(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix.
    
    Args:
        A: 2x2 numpy array
    
    Returns:
        U: 2x2 orthogonal matrix (left singular vectors)
        s: 1D array of singular values
        V: 2x2 matrix (right singular vectors)
    """
    temp=np.dot(np.transpose(A),A)
    S,V=np.linalg.eigh(temp)
    index=np.flip(np.argsort(S))
    S=np.flip(np.sort(S))
    V=np.transpose(V[:,index])
    for n in range(len(S)):
        S[n]=S[n]**.5
    U=np.zeros((len(A),len(S)))
    for col in range(len(S)):
        U[col]=np.dot(A,V[col])/S[col]
    U=np.transpose(U)
    return U,np.real(S),V