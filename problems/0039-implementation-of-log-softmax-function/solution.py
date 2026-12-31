import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    max_val=np.max(scores)
    exp_values=np.exp(scores-max_val)
    sum_exp=np.sum(exp_values)
    return np.log(exp_values/sum_exp)