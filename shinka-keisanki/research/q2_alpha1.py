# 番外⑭の F(α) の α = 1 のピークの正体：x_j = N_smooth(γ_j) = j − ½ − S(γ_j) なので
# e^{2πi x_j} = −e^{−2πi S_j}。S の揺らぎが小さい（飽和している）ほど、位相がそろってピークが立つ
import numpy as np, mpmath as mp
g = np.loadtxt('data_odlyzko/zeros1.txt')
j = np.arange(1, len(g) + 1)
x = np.array([float(mp.siegeltheta(t)) for t in g[:2000]]) / np.pi + 1      # 厳密な θ で確認
xa = g / (2 * np.pi) * np.log(g / (2 * np.pi * np.e)) + 7 / 8
print('theta vs asymptotic (first 2000, from 100th):', np.max(np.abs(x[100:] - xa[100:2000])))
S = j - 0.5 - xa
for lo, hi in [(1000, 10000), (10000, 40000), (40000, 100000)]:
    s = S[lo:hi]; m = np.mean(np.exp(-2j * np.pi * s))
    print(f'{lo}-{hi}: mean S {s.mean():+.4f}  var S {s.var():.4f}  |E e^(-2πiS)| {abs(m):.4f}  gauss pred e^(-2π²var) {np.exp(-2*np.pi**2*s.var()):.4f}  max|S| {np.abs(s).max():.3f}')
# 推定器（窓 400、テーパー sin²）での α = 1 の値の予測：1 + |m|²((Σw)²/Σw² − 1)
W = 400; y = np.arange(W); w = np.sin(np.pi * y / (W - 1)) ** 2
s = S[1000:]; m = np.mean(np.exp(-2j * np.pi * s))
print('predicted F(1) ~', 1 + abs(m) ** 2 * (w.sum() ** 2 / (w ** 2).sum() - 1), ' measured (l3) 4.17')
# 比較：S をランダムな t で（Selberg：Var ≈ (lnln T + c)/(2π²)）
rng = np.random.default_rng(0); t = rng.uniform(g[40000], g[-1], 50000)
St = np.searchsorted(g, t) - (t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8)
print(f'random t (40000-100000): var S {St.var():.4f}; at zeros var {S[40000:].var():.4f}; Berry Σ²∞/2 = {(np.log(np.log(np.median(g[40000:])/(2*np.pi)))+1.4009)/np.pi**2/2:.4f}')
