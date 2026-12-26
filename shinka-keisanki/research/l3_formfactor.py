# 形状因子 F(α)（Montgomery のペア相関の測度のフーリエ変換）を、零点と CUE に同じ推定法で
import numpy as np, json
g = np.loadtxt('data_odlyzko/zeros1.txt')
x = g / (2 * np.pi) * np.log(g / (2 * np.pi * np.e)) + 7 / 8
al = np.arange(0.02, 2.51, 0.02)
def est(chunks):
    F = np.zeros(len(al))
    for y in chunks:
        y = y - y[0]; Lw = y[-1]; w = np.sin(np.pi * y / Lw) ** 2
        E = np.exp(2j * np.pi * np.outer(al, y))
        F += np.abs(E @ w) ** 2 / np.sum(w ** 2)
    return F / len(chunks)
W = 400
Fz = est([x[k:k + W] for k in range(1000, len(x) - W, W)])
rng = np.random.default_rng(0)
ch = []
for _ in range(240):
    Z = (rng.standard_normal((W, W)) + 1j * rng.standard_normal((W, W))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z); Q = Q * (np.diag(R) / np.abs(np.diag(R)))
    th = np.sort(np.angle(np.linalg.eigvals(Q))) * W / (2 * np.pi)
    ch.append(th)
Fc = est(ch)
# 数の分散：厳密な GUE Σ²(L) = L − 2∫_0^L (L−r)(sin πr/πr)² dr
def s2gue(L):
    r = np.linspace(1e-9, L, 4000); y = (np.sin(np.pi * r) / (np.pi * r)) ** 2
    return L - 2 * np.trapz((L - r) * y, r)
xx = x[1000:]
print('L  zeros  GUE(exact)')
nv = []
for L in [0.25, 0.5, 1, 2, 4, 8, 16, 32]:
    st = rng.uniform(xx[0], xx[-1] - L, 40000)
    n = np.searchsorted(xx, st + L) - np.searchsorted(xx, st)
    nv.append([L, n.var(), s2gue(L)]); print(f'{L:5}  {n.var():.4f}  {s2gue(L):.4f}')
print('alpha  zeros  CUE  min(a,1)')
for i in range(4, len(al), 10):
    print(f'{al[i]:.2f}  {Fz[i]:.3f}  {Fc[i]:.3f}  {min(al[i],1):.3f}')
json.dump({'alpha': al.tolist(), 'Fz': Fz.tolist(), 'Fc': Fc.tolist(), 'nv': nv}, open('l3_formfactor.json', 'w'))
