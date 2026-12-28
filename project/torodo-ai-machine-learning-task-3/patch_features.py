"""Hand-made features for 48 x 48 greyscale fabric patches.

Tantuvi Textiles (fictional), inspection and folding department. Torodo AI & ML Task 3.

This file is given to you so you can spend your time on the labels, not on image features.
You may use it as it is, change it, or replace it with your own model (for example a small CNN).

Usage:
    from patch_features import patch_features, FEATURE_NAMES
    x = patch_features("images/train/patch_0001.png")   # numpy array, len(FEATURE_NAMES) values

Needs only numpy and Pillow.
"""
from __future__ import annotations

import numpy as np
from PIL import Image

FEATURE_NAMES = [
    "mean", "std", "p1_minus_median", "p99_minus_median",
    "dark_frac", "very_dark_frac", "bright_frac",
    "smooth_min_minus_median", "smooth_max_minus_median",
    "column_dip", "column_profile_std",
    "horizontal_streak_max", "vertical_streak_min",
    "weave_strength", "large_scale_range",
    "blob_below_plane", "blob_above_plane",
    "dark_blob_height", "dark_blob_width",
]


def _blur1d(a: np.ndarray, k: int, axis: int) -> np.ndarray:
    """Moving average of width k along one axis, edges padded with the edge value."""
    if k <= 1:
        return a
    pad = [(0, 0)] * a.ndim
    pad[axis] = (k // 2, k - 1 - k // 2)
    p = np.pad(a, pad, mode="edge")
    c = np.cumsum(p, axis=axis)
    zero_shape = list(c.shape)
    zero_shape[axis] = 1
    c = np.concatenate([np.zeros(zero_shape), c], axis=axis)
    hi = np.take(c, np.arange(k, c.shape[axis]), axis=axis)
    lo = np.take(c, np.arange(0, c.shape[axis] - k), axis=axis)
    return (hi - lo) / k


def _box(a: np.ndarray, ky: int, kx: int) -> np.ndarray:
    return _blur1d(_blur1d(a, ky, 0), kx, 1)


def load_patch(path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("L"), dtype=float)


def patch_features(path_or_array) -> np.ndarray:
    img = path_or_array if isinstance(path_or_array, np.ndarray) else load_patch(path_or_array)
    img = img.astype(float)
    med = float(np.median(img))
    s5 = _box(img, 5, 5)                 # removes the weave pattern
    s9 = _box(img, 9, 9)                 # large-scale shading only

    col = img.mean(axis=0)
    col_hp = col - _blur1d(col, 9, 0)
    h_streak = _box(img, 3, 11) - med    # long in x, thin in y
    v_streak = _box(img, 11, 1) - med    # long in y, thin in x

    # fit a plane to the large-scale shading so uneven lighting is not mistaken for a stain
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    A = np.column_stack([np.ones(img.size), xx.ravel(), yy.ravel()])
    coef, *_ = np.linalg.lstsq(A, s9.ravel(), rcond=None)
    resid = s9 - (A @ coef).reshape(img.shape)

    dark = s5 < med - 25
    if dark.any():
        rows = np.where(dark.any(axis=1))[0]
        cols = np.where(dark.any(axis=0))[0]
        blob_h, blob_w = rows.max() - rows.min() + 1, cols.max() - cols.min() + 1
    else:
        blob_h = blob_w = 0

    return np.array([
        img.mean(), img.std(),
        np.percentile(img, 1) - med, np.percentile(img, 99) - med,
        np.mean(s5 < med - 12), np.mean(s5 < med - 40), np.mean(s5 > med + 10),
        s5.min() - med, s5.max() - med,
        col_hp.min(), col_hp.std(),
        h_streak.max(), v_streak.min(),
        np.std(img - s5), s9.max() - s9.min(),
        resid.min(), resid.max(),
        blob_h, blob_w,
    ], dtype=float)


if __name__ == "__main__":
    import sys
    for p in sys.argv[1:]:
        print(p, dict(zip(FEATURE_NAMES, np.round(patch_features(p), 2))))
