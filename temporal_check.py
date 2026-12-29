"""Floating-point diagnostics for log W, not interval certificates.

Long-double FFT of the reciprocal weights, independently sampled
by direct convolution. Only m=1,2,3,4 in the default panel.
"""

import csv
import numpy as np
from scipy.signal import fftconvolve
from scipy.special import ndtr

pi = np.longdouble("3.141592653589793238462643383279502884")


def grid(m, cap=1300000):
    q = [1]
    p = [0]
    last_q = 0
    last_p = 1
    while True:
        for digit in [m, 2]:
            q.append(digit * q[-1] + last_q)
            p.append(digit * p[-1] + last_p)
            last_q = q[-2]
            last_p = p[-2]
        if q[-1] > cap:
            return
        if len(q) >= 5:
            yield q.copy(), p[-1]


def evaluate(m, q, p, plot_data=None):
    Q = q[-1]
    h = len(q) // 2
    a = 2 / (m + np.sqrt(np.longdouble(m * (m + 2))))
    delta = 1 / (Q * (m + 1 / (2 + a)) + q[-2])
    ix = np.arange(Q, dtype=np.int64)
    x = (ix * p % Q).astype(np.longdouble) / Q + ix * (delta / Q)
    assert x.min() >= 0 and x.max() < 1
    w = np.r_[
        np.longdouble(1),
        np.exp(-np.cumsum(np.log(2 * np.sin(pi * np.minimum(x[1:], 1 - x[1:]))))),
    ]
    W = fftconvolve(w, w)[:Q]
    assert W.min() > 0
    chosen = sorted(
        set(
            np.linspace(0, Q - 1, 31, dtype=int).tolist()
            + [i for v in q for i in (v - 1, v) if i < Q]
        )
    )
    err = max(abs(W[j] / np.dot(w[: j + 1], w[j::-1]) - 1) for j in chosen)
    assert err < 1e-8
    F = np.log(W.astype(float))
    # Greedy decoding, independent high and low block evaluation.
    cut = 2 * (h // 2)
    rem = ix.copy()
    hi = np.zeros_like(ix)
    middle = None
    for r in range(len(q) - 2, cut - 1, -1):
        digit = rem // q[r]
        assert digit.max() <= (m if r % 2 == 0 else 2)
        rem -= digit * q[r]
        if r == cut + 1:
            middle = digit == 0
        if r == cut:
            middle &= digit == 0
            digit = np.minimum(digit, m - 1)
        hi += digit * q[r - cut]
    assert rem.max() < q[cut] and hi.max() < q[2 * h - cut]
    defect = F - F[rem] - F[hi]
    vals = F[2::2]
    mean = vals.mean()
    sd = vals.std()
    z = (vals - mean) / sd
    cdf = ndtr(np.sort(z))
    unif = np.arange(len(vals)) / len(vals)
    ks = max(max(cdf - unif), max(unif + 1 / len(vals) - cdf))
    if plot_data is not None:
        for v in np.linspace(-3, 3, 301):
            plot_data.append([m, h, round(v, 3), np.mean(z <= v), ndtr(v)])
    return [
        m,
        h,
        Q,
        len(vals),
        mean,
        mean / h,
        sd * sd,
        sd * sd / h,
        (z**3).mean(),
        (z**4).mean() - 3,
        ks,
        np.sqrt(np.mean(defect**2)),
        np.amax(abs(defect)),
        F[middle].mean() - F.mean(),
        float(err),
    ]


def main():
    out = []
    graph = []
    for m in [1, 2, 3, 4]:
        panels = list(grid(m))
        for q, p in panels:
            row = evaluate(m, q, p, graph if q == panels[-1][0] else None)
            out.append(row)
        print("Last panel", out[-1])
    with open("temporal.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(
            (
                "m h Q even_count mean mean_per_pair variance variance_per_pair skew excess ks_fitted"
                " rms_split_error max_split_error central_zero_shift max_direct_relative_error"
            ).split()
        )
        wr.writerows(out)
    with open("empirical.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow("m h z ecdf standard_normal".split())
        wr.writerows(graph)
    print(len(out), "rows,", sum(row[3] for row in out), "even indices.")


if __name__ == "__main__":
    main()
