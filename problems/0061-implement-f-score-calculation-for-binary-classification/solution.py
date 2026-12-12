
import numpy as np

def f_score(y_true, y_pred, beta):
    y_true=np.array(y_true)
    y_pred=np.array(y_pred)

    TP = np.sum((y_true == 1) & (y_pred == 1))
    FP = np.sum((y_true == 0) & (y_pred == 1))
    FN = np.sum((y_true == 1) & (y_pred == 0))
    if TP+FP==0:
        precision=0.0
    else:
        precision=TP/(TP + FP)
    if TP+FN==0:
        recall=0.0
    else:
        recall=TP/(TP+FN)
    beta_squared=beta**2
    denominator=(beta_squared*precision)+recall
    if denominator==0:
        return 0.0
    score=(1+beta_squared)*(precision*recall)/denominator
    return round(float(score), 3)
