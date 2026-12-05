
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    y_true=np.array(y_true,dtype=float)
    y_pred=np.array(y_pred,dtype=float)
    mean=np.mean(y_true)
    ss_total=np.sum((y_true-mean)**2)
    ss_residual=np.sum((y_true-y_pred)**2)
    if ss_total==0:
        return 1.0 if ss_residual==0 else 0.0
    score=1-(ss_residual/ss_total)
    return round(float(score),3)
