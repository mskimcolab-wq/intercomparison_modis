"""Metrics for already matched, unit-consistent radiances."""
import numpy as np


def evaluate(reference, observed):
    x, y = np.asarray(reference, float), np.asarray(observed, float)
    if x.shape != y.shape:
        raise ValueError('Input shapes must agree')
    valid = np.isfinite(x) & np.isfinite(y) & (x > 0)
    x, y = x[valid], y[valid]
    if not x.size:
        raise ValueError('No valid pairs')
    d = y - x
    rmse = float(np.sqrt(np.mean(d**2)))
    sst = np.sum((x - x.mean())**2)
    return {'n': int(x.size), 'bias': float(d.mean()),
            'rmse': rmse, 'rrmse_percent': 100*rmse/float(x.mean()),
            'mape_percent': float(100*np.mean(np.abs(d/x))),
            'r2': float(1-np.sum(d**2)/sst) if sst > 0 else None}
