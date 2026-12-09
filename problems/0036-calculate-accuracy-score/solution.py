import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    correct = (y_true == y_pred)
    correct_count = np.sum(correct)
    total = len(y_true)
    accuracy = correct_count / total

    return float(accuracy)
    pass