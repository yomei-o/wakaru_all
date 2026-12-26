# 数の分散の飽和（Berry 1988：素数＝周期軌道が長距離の揺らぎを抑える）を高さ別に
import numpy as np
g = np.loadtxt('data_odlyzko/zeros1.txt')
x = g / (2 * np.pi) * np.log(g / (2 * np.pi * np.e)) + 7 / 8
rng = np.random.default_rng(1)
for lo, hi in [(1000, 10000), (10000, 40000), (40000, 100000)]:
    xx = x[lo:hi]; T = np.median(g[lo:hi])
    v = []
    for L in [8, 16, 32]:
        st = rng.uniform(xx[0], xx[-1] - L, 40000)
        n = np.searchsorted(xx, st + L) - np.searchsorted(xx, st); v.append(n.var())
    berry = (np.log(np.log(T / (2 * np.pi))) + 1.4009) / np.pi**2
    print(f'zeros {lo}-{hi} (T~{T:.0f}): Sigma2(8,16,32) = {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}  mean {np.mean(v):.4f}   (lnln(T/2pi)+1.4009)/pi^2 = {berry:.4f}')
