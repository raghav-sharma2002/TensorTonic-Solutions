import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    x = np.asarray(X,dtype=float)
    mean = np.mean(x,axis=axis, keepdims=True)
    stds = np.std(x,axis=axis,keepdims=True)
    standardize = np.zeros_like(x)
    np.divide(x-mean,stds,out=standardize,where =stds>eps)
    return standardize
    