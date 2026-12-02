import numpy as np
from collections import Counter

def dummy_classifier(y_train, n_test, strategy, constant=None):
    div=sorted(set(y_train))
    counts={}
    for i in div:
        counts[i]=y_train.count(i)
    preds=[]
    if strategy=='most_frequent':
        max_count=max(counts.values())
        for i in div:
            if counts[i]==max_count:
                preds=[i]*n_test
                break  
    elif strategy=='constant':
        preds=[constant]*n_test
    elif strategy=='uniform':
        k=len(div)
        for i in range(n_test):
            preds.append(div[i%k])
    elif strategy=='stratified':
        allocs={}
        remainders=[]
        for c in div:
            exact=n_test*counts[c]/len(y_train)
            allocs[c]=int(exact)
            frac=exact-int(exact)
            remainders.append((frac,c))
        remaining=n_test-sum(allocs.values())
        remainders.sort(key=lambda x:(-x[0],x[1]))
        for i in range(remaining):
            c=remainders[i][1]
            allocs[c]+=1
        for c in div:
            preds.extend([c]*allocs[c])
    return preds              
    """
    Produce baseline predictions of length n_test using the given strategy.
    Returns a Python list of predicted labels.
    """
    pass
