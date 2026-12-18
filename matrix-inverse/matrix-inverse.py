import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code
    a = np.array(A)
    aug_a = np.concatenate((a,np.eye(*a.shape)),axis=1)
    rows = a.shape[0]
    for i in range(rows):
        pivot_row = i + np.argmax(np.abs(aug_a[i:,i]))
        if abs(aug_a[pivot_row, i]) < 1e-12:
            return None

        aug_a[[i, pivot_row]] = aug_a[[pivot_row, i]]
        pivot_value = aug_a[i,i]
        aug_a[i, :] /= pivot_value

        for j in range(rows):

            if j == i:
                continue

            factor = aug_a[j,i]
            aug_a[j, :] -= factor * aug_a[i, :]

    return aug_a[:, rows:]

        
    
    pass