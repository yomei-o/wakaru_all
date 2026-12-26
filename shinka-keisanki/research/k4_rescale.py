# 尺度の取り方の影響：展開 x(t)（ガンマ因子込み）を γ に戻し、x = γ·ln(q/π)/(2π) などと比べる
import json, numpy as np, mpmath as mp
d = json.load(open('k2_families.json'))
def unfold_grid(q, a):
    ts = np.linspace(0, 6, 601)
    dens = [(float(mp.log(q / mp.pi)) + float(mp.re(mp.digamma((0.5 + a + 1j * u) / 2)))) / (2 * np.pi) for u in ts]
    X = np.concatenate([[0], np.cumsum((np.array(dens[1:]) + np.array(dens[:-1])) / 2 * (ts[1] - ts[0]))])
    return ts, X
res = {'real': {'g': [], 'q': []}, 'cplx': {'g': [], 'q': []}}
cache = {}
for kind, q, a, xs, z0 in d:
    key = (q, a)
    if key not in cache: cache[key] = unfold_grid(q, a)
    ts, X = cache[key]
    for x in xs:
        res[kind]['g'].append(np.interp(x, X, ts)); res[kind]['q'].append(q)
def usp(x): return 1 - np.sin(2 * np.pi * x) / (2 * np.pi * x)
n = 100
for scale_name, sc in [('ln(q/pi)/2pi', lambda q: np.log(q / np.pi) / (2 * np.pi)), ('ln(q/2pi)/2pi', lambda q: np.log(q / (2*np.pi)) / (2 * np.pi)), ('ln q /2pi', lambda q: np.log(q) / (2 * np.pi))]:
    print('scale', scale_name)
    for k in res:
        g = np.array(res[k]['g']); q = np.array(res[k]['q']); x = g * sc(q)
        c04 = np.sum(x < 0.4) / n; c1 = np.sum(x < 1.0) / n; c2 = np.sum(x < 2.0) / n
        print(f'  {k}: N(x<0.4)={c04:.2f}  N(x<1)={c1:.2f}  N(x<2)={c2:.2f}   (USp: 0.116, 0.774?, ; U: 0.4, 1, 2)')
xs = np.linspace(1e-6, 1, 4001); print('USp integral to 1:', np.trapezoid(usp(xs), xs).round(3), ' to 2:', np.trapezoid(usp(np.linspace(1e-6,2,8001)), np.linspace(1e-6,2,8001)).round(3))
# 生の γ の最小値の分布
for k in res:
    g = np.array(res[k]['g']); print(k, 'lowest gammas', np.sort(g)[:8].round(3))
# 対照の家族で割る：ガンマ因子など両方に共通の有限 q の効果を打ち消し、比 ≈ W_USp(x)/W_U(x) = 1 − sin2πx/2πx を見る
print('\nratio real/cplx in bins (scale ln(q/2pi)/2pi)')
sc = lambda q: np.log(q / (2*np.pi)) / (2 * np.pi)
xr = np.array(res['real']['g']) * sc(np.array(res['real']['q'])); xc = np.array(res['cplx']['g']) * sc(np.array(res['cplx']['q']))
edges = np.array([0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0])
hr, _ = np.histogram(xr, edges); hc, _ = np.histogram(xc, edges)
rows = []
for i in range(len(edges) - 1):
    m = np.linspace(edges[i] + 1e-6, edges[i+1], 400); pred = usp(m).mean()
    r = hr[i] / hc[i] if hc[i] else np.nan; err = r * np.sqrt(1/max(hr[i],1) + 1/max(hc[i],1))
    rows.append([edges[i], edges[i+1], int(hr[i]), int(hc[i]), r, err, pred])
    print(f'[{edges[i]:.2f},{edges[i+1]:.2f}): real {hr[i]:3d}  cplx {hc[i]:3d}  ratio {r:.2f} ± {err:.2f}   USp/U pred {pred:.2f}')
print('P(gamma<0.15): real', np.mean(np.array([min([g for g,qq in zip(res["real"]["g"],res["real"]["q"]) if qq==q] or [9]) for q in set(res["real"]["q"])]) < 0.15), ' cplx', np.mean(np.array([min([g for g,qq in zip(res["cplx"]["g"],res["cplx"]["q"]) if qq==q] or [9]) for q in set(res["cplx"]["q"])]) < 0.15))
json.dump(rows, open('k4_ratio.json', 'w'))
