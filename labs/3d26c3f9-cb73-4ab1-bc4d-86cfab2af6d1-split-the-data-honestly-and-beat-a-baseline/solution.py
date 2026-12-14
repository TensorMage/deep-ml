# --- cell 1 ---
import numpy as np


def split_and_baseline(X, y, train_frac, val_frac, test_frac, seed):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    n = X.shape[0]

    rng = np.random.default_rng(seed)
    perm = rng.permutation(n)

    n_train = int(round(n * train_frac))
    n_val = int(round(n * val_frac))

    train_idx = perm[:n_train]
    val_idx = perm[n_train : n_train + n_val]
    test_idx = perm[n_train + n_val :]

    X_train, y_train = X[train_idx], y[train_idx]
    X_test = X[test_idx]

    if X_train.ndim == 1:
        X_train = X_train[:, None]
        X_test = X_test[:, None]
    mean = X_train.mean(axis=0)
    std = X_train.std(axis=0)
    std[std == 0] = 1.0

    X_train_norm = (X_train - mean) / std
    X_test_norm = (X_test - mean) / std

    X_tr_b = np.column_stack([np.ones(len(X_train_norm)), X_train_norm])
    X_te_b = np.column_stack([np.ones(len(X_test_norm)), X_test_norm])

    alpha = 1.0
    reg = alpha * np.eye(X_tr_b.shape[1])
    reg[0, 0] = 0.0

    weights = np.linalg.solve(X_tr_b.T @ X_tr_b + reg, X_tr_b.T @ y_train)
    test_predictions = X_te_b @ weights

    return test_predictions, train_idx, val_idx, test_idx