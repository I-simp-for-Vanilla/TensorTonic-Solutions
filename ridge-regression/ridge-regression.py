import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X_np, y_np = np.array(X), np.array(y)
    XtX = np.transpose(X_np) @ X_np
    lamI = lam * np.identity(np.shape(X)[1])
    w = np.linalg.inv(XtX + lamI) @ np.transpose(X_np) @ y_np
    return w