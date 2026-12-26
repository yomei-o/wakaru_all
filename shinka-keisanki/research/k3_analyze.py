# 家族ごとの「1 点密度」：中心 s=½ のそばで零点がどう分布するか
import json, numpy as np
d = json.load(open('k2_families.json'))
fam = {'real': [], 'cplx': []}; first = {'real': [], 'cplx': []}
for kind, q, a, xs, z0 in d:
    xs = [x for x in xs if x > 1e-6]
    fam[kind] += xs
    if xs: first[kind].append(min(xs))
edges = np.linspace(0, 2.4, 13); c = (edges[1:] + edges[:-1]) / 2; dx = edges[1] - edges[0]
def usp(x): return 1 - np.sin(2 * np.pi * x) / (2 * np.pi * x)
n = {k: sum(1 for r in d if r[0] == k) for k in fam}
print('x      real(USp?)  USp     cplx(U?)  U')
out = {}
for k in fam:
    h, _ = np.histogram(fam[k], edges); out[k] = (h / (n[k] * dx)).tolist()
for i in range(len(c)):
    print(f'{c[i]:.1f}   {out["real"][i]:.3f}     {usp(c[i]):.3f}   {out["cplx"][i]:.3f}    1.000')
for k in fam:
    f = np.array(first[k]); print(k, 'n', n[k], 'first zero mean', f.mean().round(3), 'median', np.median(f).round(3), 'P(first<0.25)', np.mean(f < 0.25).round(3))
# 0〜0.4 の区間の零点の数（USp の予言：∫_0^0.4 (1 − sin2πx/2πx) dx、U：0.4）
from math import pi
xs = np.linspace(1e-6, 0.4, 4001); pred = np.trapezoid(usp(xs), xs)
for k in fam:
    cnt = np.sum(np.array(fam[k]) < 0.4) / n[k]
    print(k, 'zeros in [0,0.4] per L-function', round(cnt, 3), ' USp pred', round(pred, 3), ' U pred 0.4', ' sigma ~', round(np.sqrt(cnt / n[k]), 3))
json.dump({'c': c.tolist(), 'dens': out, 'first': first}, open('k3_density.json', 'w'))
