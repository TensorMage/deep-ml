import numpy as np
def softmax_derivative(x: list[float]) -> list[list[float]]:
    """
    Compute the Jacobian matrix of the softmax function.
    
    Args:
        x: Input vector of real numbers
        
    Returns:
        Jacobian matrix J where J[i][j] = d(softmax_i)/d(x_j)
    """
    exp_values=np.exp(x-np.max(x))
    s=exp_values/np.sum(exp_values)
    n=len(s)
    J=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            if i==j:
                J[i][j]=s[i]*(1-s[i])
            else:
                J[i][j]=-s[i]*s[j]
    return J.tolist()