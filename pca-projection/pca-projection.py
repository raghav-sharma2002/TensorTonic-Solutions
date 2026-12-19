import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    x = np.asarray(X, dtype = float)
    x_cen = x - np.mean(x,axis=0)
    cov = np.cov(x_cen, rowvar = False)
    _,eigenvec = np.linalg.eigh(cov)
    sorted = eigenvec[:,::-1]
    top_k = sorted[:,:k]
    proj = x_cen @ top_k
    return proj.tolist()