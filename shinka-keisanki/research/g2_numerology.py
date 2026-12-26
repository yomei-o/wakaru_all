# 数合わせの罠：ζ の零点から素粒子の数を「作る」と、どれだけ当たるか
import json, numpy as np
g = np.array(json.load(open('p1_zeros.json')))[:100]
targets = {'m_mu/m_e': 206.7682830, 'm_tau/m_mu': 16.8170, 'm_p/m_e': 1836.15267,
           '1/alpha': 137.035999, 'm_tau/m_e': 3477.23, 'm_W/m_Z': 0.88145}
i, j = np.meshgrid(np.arange(100), np.arange(100), indexing='ij'); m = i != j
A, B = g[i][m], g[j][m]
forms = {'g_i': g, 'g_i/g_j': A / B, 'g_i*g_j': A * B, 'g_i+g_j': A + B, '|g_i-g_j|': np.abs(A - B),
         'g_i^2/g_j': A**2 / B, 'sqrt(g_i g_j)': np.sqrt(A * B), 'g_i/(2pi)': g / (2 * np.pi), 'g_i*pi': g * np.pi}
names = []; vals = []
for k, v in forms.items():
    vals.append(np.asarray(v)); names += [k] * len(v)
V = np.concatenate(vals); names = np.array(names); order = np.argsort(V); V = V[order]; names = names[order]
print('formulas', len(V))
def best(t):
    k = np.searchsorted(V, t); c = [x for x in (k - 1, k) if 0 <= x < len(V)]
    x = min(c, key=lambda x: abs(V[x] - t)); return abs(V[x] / t - 1), names[x], V[x]
def hits(t, tol):
    return np.searchsorted(V, t * (1 + tol)) - np.searchsorted(V, t * (1 - tol))
for tol in [1e-3, 1e-4]:
    print(f'--- tol {tol}')
    for k, t in targets.items():
        e, nm, v = best(t)
        print(f'{k:11s} {t:12.6f} hits={hits(t, tol):4d}  best {nm:13s}={v:.6f} rel {e:.1e}')
# 対照：でたらめな数（同じ範囲、対数一様）でも同じだけ当たる
rng = np.random.default_rng(0)
for lo, hi in [(10, 50), (100, 300), (1000, 4000)]:
    R = np.exp(rng.uniform(np.log(lo), np.log(hi), 2000))
    b = np.array([best(t)[0] for t in R])
    h = np.array([hits(t, 1e-4) for t in R])
    print(f'random targets [{lo},{hi}]: median best rel {np.median(b):.1e}, P(hit within 1e-4) {np.mean(h > 0):.3f}, mean hits {h.mean():.2f}')
