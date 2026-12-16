import numpy as np

def adam_optimizer(f, grad, x0, learning_rate=0.001, beta1=0.9, beta2=0.999, epsilon=1e-8, num_iterations=10):
    # Note: `f` is accepted only for interface parity with the PyTorch/Tinygrad
    # variants, which derive gradients from it via autograd. This version uses
    # `grad` only — the objective value `f` is never evaluated.
    # Your code here
    moment1=np.zeros_like(x0)
    moment2=np.zeros_like(x0)
    for t in range(num_iterations+1):
        if t==0:
            continue
        gradient=grad(x0)
        moment1*=beta1
        moment1+=(1-beta1)*gradient
        bm1=moment1/(1-beta1**t)
        moment2*=beta2
        moment2+=(1-beta2)*gradient**2
        bm2=moment2/(1-beta2**t)
        x0-=learning_rate*bm1/(bm2**0.5+epsilon)
    return x0