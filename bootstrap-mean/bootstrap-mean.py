import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    rng = np.random.default_rng(seed)
    data = np.asarray(x,dtype=float)
    n = len(data)
    bootstrap = rng.choice(data, size=(n_bootstrap, n), replace=True)
    boot_mean = np.mean(bootstrap, axis=1)
    alpha = (1-ci)/2
    mean = np.mean(boot_mean)
    lower, upper = np.quantile(boot_mean, [alpha, 1 - alpha])
    return {
        "bootstrap_mean": float(mean),
        "lower": float(lower),
        "upper": float(upper)
    }