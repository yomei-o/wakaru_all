# 零点 10 万個（Odlyzko）：原子核（GOE, β=1）と零点（GUE, β=2）の区別
import numpy as np, json
g = np.loadtxt('data_odlyzko/zeros1.txt')
p1 = np.array(json.load(open('p1_zeros.json')))
print('N', len(g), 'max', g[-1], 'check vs p1 max diff', np.max(np.abs(g[:300] - p1)))
# 展開（平均間隔 1 に）：N(t) = t/2π ln(t/2πe) + 7/8
x = g / (2 * np.pi) * np.log(g / (2 * np.pi * np.e)) + 7 / 8
s = np.diff(x)[1000:]          # 低い零点を除く
print('mean spacing', s.mean(), 'n', len(s))
def gue(s): return 32 / np.pi**2 * s**2 * np.exp(-4 * s**2 / np.pi)
def goe(s): return np.pi / 2 * s * np.exp(-np.pi * s**2 / 4)
def gse(s): return 2**18 / (3**6 * np.pi**3) * s**4 * np.exp(-64 * s**2 / (9 * np.pi))
edges = np.linspace(0, 3, 31); h, _ = np.histogram(s, edges, density=True); c = (edges[1:] + edges[:-1]) / 2
print('s    zeros   GUE    GOE    Poisson')
for i in range(0, 30, 2):
    print(f'{c[i]:.2f}  {h[i]:.3f}  {gue(c[i]):.3f}  {goe(c[i]):.3f}  {np.exp(-c[i]):.3f}')
# 小さい間隔の割合：P(s<x) ∝ x^(β+1)
import mpmath as mp
def quad(f, a, b): return (float(mp.quad(lambda u: f(float(u)), [a, b])), 0)
for xx in [0.1, 0.2, 0.3]:
    print(f'P(s<{xx}): zeros {np.mean(s < xx):.5f}  GUE {quad(gue, 0, xx)[0]:.5f}  GOE {quad(goe, 0, xx)[0]:.5f}  GSE {quad(gse,0,xx)[0]:.6f}')
xs = np.array([0.05, 0.1, 0.15, 0.2, 0.25]); P = np.array([np.mean(s < v) for v in xs])
beta = np.polyfit(np.log(xs), np.log(P), 1)[0] - 1
print('fitted beta from small-s slope:', beta)
# 数の分散 Σ²(L)：GUE (1/π²)(ln 2πL + γ + 1 − π²/8)、GOE (2/π²)(ln 2πL + γ + 1 − π²/8)
xx = x[1000:]; eg = 0.5772156649
print('L   zeros   GUE   GOE')
for L in [0.5, 1, 2, 4, 8, 16]:
    st = np.random.default_rng(0).uniform(xx[0], xx[-1] - L, 20000)
    n = np.searchsorted(xx, st + L) - np.searchsorted(xx, st)
    print(f'{L:4}  {n.var():.4f}  {(np.log(2*np.pi*L)+eg+1-np.pi**2/8)/np.pi**2:.4f}  {2*(np.log(2*np.pi*L)+eg+1-np.pi**2/8)/np.pi**2:.4f}')
# 形状因子 F(α)：Montgomery（RH 下で |α|<1 は定理）GUE = min(|α|,1)、GOE = 2|α| − |α| ln(1+2|α|)
al = np.array([0.1, 0.25, 0.5, 0.75, 0.9, 1.1, 1.5, 2.0])
F = np.zeros(len(al)); cnt = 0; W = 2000
for k in range(1000, len(x) - W, W):
    y = x[k:k + W] - x[k]; Lw = y[-1]; w = np.sin(np.pi * y / Lw)**2   # テーパー
    for i, a in enumerate(al):
        F[i] += np.abs(np.sum(w * np.exp(2j * np.pi * a * y)))**2 / np.sum(w**2)
    cnt += 1
F /= cnt
print('alpha  F_zeros  GUE  GOE')
for a, f in zip(al, F):
    goe_f = 2*a - a*np.log(1+2*a) if a <= 1 else 2 - a*np.log((2*a+1)/(2*a-1))
    print(f'{a:4}  {f:.3f}  {min(a,1):.3f}  {goe_f:.3f}')
json.dump({'hist_c': c.tolist(), 'hist': h.tolist(), 'beta': beta, 'alpha': al.tolist(), 'F': F.tolist()}, open('l2_spacing.json', 'w'))
