# ボゾン化：零点（フェルミ粒子）の揺らぎ = 対数相関するボース場
# log|ζ(1/2+it)| を t ∈ [T, T+L] で細かく計算し、共分散が -½ ln h になるか（Fyodorov–Hiary–Keating の見方）
import numpy as np, mpmath as mp, json, sys, time
mp.mp.dps = 15
T = float(sys.argv[1]) if len(sys.argv) > 1 else 1e5
L, dt = 2000.0, 0.04
ts = T + np.arange(0, L, dt)
def f(t):
    return float(mp.log(abs(mp.zeta(mp.mpf(0.5) + 1j * mp.mpf(t)))))
if __name__ == '__main__':
    t0 = time.time()
    from multiprocessing import Pool
    with Pool(4) as P: v = np.array(P.map(f, ts, chunksize=200))
    print('eval time', time.time() - t0, 'points', len(ts))
    v = np.where(np.isfinite(v), v, np.nan)
    m = np.nanmean(v); s2 = np.nanvar(v)
    print(f'T={T:g}: mean log|zeta| = {m:.4f}, var = {s2:.4f}, 0.5*lnln T = {0.5*np.log(np.log(T)):.4f}')
    x = np.nan_to_num(v - m)
    out = {'T': T, 'var': s2, 'mean': m, 'cov': []}
    for h in [0.04, 0.08, 0.16, 0.32, 0.64, 1.28, 2.56, 5.12]:
        k = int(round(h / dt))
        c = np.mean(x[:-k] * x[k:])
        out['cov'].append([h, c])
        print(f'h={h:5.2f}  cov={c:.4f}  -0.5 ln h = {-0.5*np.log(h):.4f}   cov + 0.5 ln h = {c + 0.5*np.log(h):.4f}')
    # 分布の歪度・尖度（Selberg の中心極限定理ならガウス）
    z = (v[np.isfinite(v)] - m) / np.sqrt(s2)
    print('skew', np.mean(z**3), 'kurt-3', np.mean(z**4) - 3)
    # 粗視化した log|ζ|（幅 w の平均）の分散は ½ ln(1/w) のように減るはず
    for w in [0.08, 0.32, 1.28, 5.12]:
        k = int(round(w / dt)); n = len(x) // k
        print(f'coarse w={w}: var = {x[:n*k].reshape(n, k).mean(1).var():.4f}')
    np.save(f'g5_logzeta_{int(T)}.npy', v)
    json.dump(out, open(f'g5_logzeta_{int(T)}.json', 'w'))
