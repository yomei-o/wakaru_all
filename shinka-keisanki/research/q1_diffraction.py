# 零点の「回折像」：Σ_{γ≤T} cos(γ u) は u = ln(p^k) に鋭い谷を持つ（Landau 1911）
# Σ_{0<γ≤T} x^{iγ} ≈ −(T/2π) Λ(x)/√x  （x が素数べきのとき）、それ以外は O(log T)
import numpy as np, json
from sympy import factorint
g = np.loadtxt('data_odlyzko/zeros1.txt'); T = g[-1]
def lam(n):
    f = factorint(n)
    return np.log(list(f)[0]) if len(f) == 1 else 0.0
print('Landau check, T =', T)
print(' x   sum cos(γ ln x)   -(T/2π)Λ(x)/√x   ratio')
rows = []
for x in [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 2.5, 3.7]:
    sc = np.sum(np.cos(g * np.log(x)))
    pred = -(T / (2 * np.pi)) * (lam(int(x)) if float(x).is_integer() else 0) / np.sqrt(x)
    rows.append([x, sc, pred])
    print(f'{x:5}  {sc:12.1f}   {pred:12.1f}   {sc / pred if pred else float("nan"):.4f}')
# 回折像の曲線（なめらかな窓をかけて）：零点の数 1000 / 10000 / 100000
u = np.arange(0.3, 3.5, 0.002)
curves = {}
for N in [1000, 10000, 100000]:
    gg = g[:N]; TT = gg[-1]
    w = np.cos(np.pi * gg / (2 * TT)) ** 2           # 端の窓
    F = np.zeros(len(u))
    for k in range(0, N, 5000):
        F += (w[k:k + 5000, None] * np.cos(np.outer(gg[k:k + 5000], u))).sum(0)
    F /= (TT / (2 * np.pi))                           # Λ(n)/√n の単位に
    curves[N] = F
    # ピーク位置の検出
    idx = [i for i in range(1, len(u) - 1) if F[i] < F[i - 1] and F[i] < F[i + 1] and F[i] < -0.12]
    print(f'N={N}: dips at', [f'{np.exp(u[i]):.3f}({F[i]:.2f})' for i in idx][:14])
json.dump({'u': u.tolist(), 'curves': {str(k): v.round(4).tolist() for k, v in curves.items()}, 'landau': rows}, open('q1_diffraction.json', 'w'))
