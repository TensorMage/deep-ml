
import numpy as np

def rmse(y_true, y_pred):
    # Write your code here
    try:
        y_true=np.array(y_true,dtype=float)
        y_pred=np.array(y_pred,dtype=float)
    except ValueError:
        raise ValueError
    if y_true.shape != y_pred.shape:
        raise ValueError

    if y_true.size == 0:
        raise ValueError
    errors=y_true-y_pred
    sq_errors=errors**2
    mse=np.mean(sq_errors)
    rmse_res=np.sqrt(mse)
    return round(rmse_res,3)
