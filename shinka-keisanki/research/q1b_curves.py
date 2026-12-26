# 図用：ガウスの重み e^{-(γ/T)²} で零点を「ぼかして」回折像を作る。ピークの幅 ≈ 1/T、深さ ≈ −Λ(n)/√n
import numpy as np, json
g = np.loadtxt('data_odlyzko/zeros1.txt')
u = np.arange(0.4, 3.6, 0.001)
out = {'u0': 0.4, 'du': 0.001}
for T in [15, 50, 150, 500]:
    gg = g[g < 6 * T]; w = np.exp(-(gg / T) ** 2)
    F = np.zeros(len(u))
    for k in range(0, len(gg), 4000):
        F += (w[k:k+4000, None] * np.cos(np.outer(gg[k:k+4000], u))).sum(0)
    F /= T / (4 * np.sqrt(np.pi))
    out[str(T)] = F.round(3).tolist()
    for n, lv in [(2, np.log(2)), (6, 0), (7, np.log(7)), (8, np.log(2))]:
        i = int(round((np.log(n) - 0.4) / 0.001)); print(T, n, F[i].round(3), -lv / np.sqrt(n))
json.dump(out, open('q1b_curves.json', 'w'))
