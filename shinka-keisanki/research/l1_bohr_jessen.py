# Bohr–Jessen：t に沿った時間平均 ＝ 無限次元トーラス上のルベーグ積分
# ζ(σ+it) = Π (1 − p^-σ e^{-it ln p})^-1。ln p は有理数上独立 → (t ln p mod 2π) は無限次元トーラスを一様に埋める（Kronecker–Weyl）
# → log|ζ(σ+it)| の値の分布 ＝ θ_p を独立な一様乱数にしたランダム・オイラー積の分布
import numpy as np, mpmath as mp, json, sys
from multiprocessing import Pool
from sympy import primerange
mp.mp.dps = 15
def f(args):
    s, t = args
    return float(mp.log(abs(mp.zeta(mp.mpf(s) + 1j * mp.mpf(t)))))
if __name__ == '__main__':
    rng = np.random.default_rng(0)
    ps = np.array(list(primerange(2, 200000)), dtype=float)
    out = {}
    for s in [2.0, 1.0, 0.75, 0.6]:
        ts = rng.uniform(1e5, 2e5, 6000)
        with Pool(4) as P: v = np.array(P.map(f, [(s, t) for t in ts], chunksize=100))
        # ランダム・オイラー積（p < 2×10⁵、残りはガウスで足す）
        S = 20000; r = np.zeros(S)
        a = ps ** -s
        for k in range(0, len(ps), 2000):
            th = rng.uniform(0, 2 * np.pi, (S, len(ps[k:k + 2000])))
            r += -np.log(np.abs(1 - a[None, k:k + 2000] * np.exp(1j * th))).sum(1)
        # 打ち切りの分散 ½ Σ_{p>P} p^-2σ ≈ ½ ∫_P^∞ du/(u^{2σ} ln u)
        tv = 0.5 * float(mp.quad(lambda u: u ** (-2 * s) / mp.log(u), [2e5, mp.inf]))
        r += rng.standard_normal(S) * np.sqrt(tv)
        qs = [0.01, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99]
        qv, qr = np.quantile(v, qs), np.quantile(r, qs)
        # KS 距離
        grid = np.sort(np.concatenate([v, r]))
        ks = np.max(np.abs(np.searchsorted(np.sort(v), grid) / len(v) - np.searchsorted(np.sort(r), grid) / len(r)))
        print(f'sigma={s}: mean t {v.mean():.4f} / model {r.mean():.4f};  var t {v.var():.4f} / model {r.var():.4f};  tailvar {tv:.2e};  KS {ks:.4f}')
        print('   quantiles t    ', np.round(qv, 3))
        print('   quantiles model', np.round(qr, 3))
        out[str(s)] = {'t': v.tolist(), 'model_q': np.quantile(r, np.linspace(0.005, 0.995, 199)).tolist(), 'ks': ks,
                       'mean': [v.mean(), r.mean()], 'var': [v.var(), r.var()]}
    json.dump(out, open('l1_bohr_jessen.json', 'w'))
