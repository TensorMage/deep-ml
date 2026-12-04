import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X=np.array(X,dtype=float)
    y=np.array(y,dtype=float)

    X_transpose=X.T
    A=X_transpose@X
    B=X_transpose@y
    A_inverse=np.linalg.pinv(A)
    coeff=A_inverse@B
    result=[]
    for value in coeff:
        result.append(round(float(value),4))
    return result