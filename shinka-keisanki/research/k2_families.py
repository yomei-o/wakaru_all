# Katz–Sarnak：L 関数の「家族」ごとに、中心 s = ½ のそばの零点の対称性が変わるか
# 実二次指標 χ_d（シンプレクティック USp の予言：1 − sin(2πx)/(2πx)）と、素数 q の複素指標（ユニタリ U：1）
import mpmath as mp, numpy as np, json, sys
from multiprocessing import Pool
from k1_lfunc import kron, make_lambda, gauss_eps
from sympy import primerange, primitive_root, factorint
mp.mp.dps = 15
def unfold(t, q, a):
    # x(t) = ∫_0^t (1/2π)[ln(q/π) + Re ψ((1/2 + a + iu)/2)] du
    return float(mp.quad(lambda u: (mp.log(q / mp.pi) + mp.re(mp.digamma((0.5 + a + 1j * u) / 2))) / (2 * mp.pi), [0, t]))
def zeros_of(args):
    kind, q = args
    if kind == 'real':
        chi = [kron(q, n) for n in range(q)]; a = 0; eps = mp.mpf(1)
    else:
        g = primitive_root(q); ind = {}; v = 1
        for k in range(q - 1): ind[v] = k; v = v * g % q
        chi = [0] + [mp.expjpi(2 * mp.mpf(ind[n]) / (q - 1)) for n in range(1, q)]
        a = 0 if abs(chi[q - 1] - 1) < 1e-9 else 1
        eps = gauss_eps(chi, q, a)
    Lam = make_lambda(chi, q, a, eps)
    rot = 1 / mp.sqrt(eps)
    tmax = 4.0 * 2 * np.pi / np.log(q / np.pi)
    ts = np.arange(0.0, tmax, 0.06)
    Z = [float(mp.re(rot * Lam(mp.mpc(0.5, t)))) for t in ts]
    zs = []
    for i in range(len(ts) - 1):
        if Z[i] == 0 or Z[i] * Z[i + 1] < 0:
            f = lambda t: mp.re(rot * Lam(mp.mpc(0.5, t)))
            try: r = float(mp.findroot(f, (ts[i], ts[i + 1]), solver='anderson'))
            except Exception: r = 0.5 * (ts[i] + ts[i + 1])
            zs.append(r)
    return kind, q, a, [unfold(z, q, a) for z in zs], float(Z[0])
if __name__ == '__main__':
    lo, hi, n = 1000, 3000, int(sys.argv[1]) if len(sys.argv) > 1 else 120
    def fundamental(d):
        f = factorint(d)
        if d % 4 == 1: return all(e == 1 for e in f.values())
        if d % 4 == 0:
            m = d // 4
            return m % 4 in (2, 3) and all(e == 1 for p, e in factorint(m).items())
        return False
    ds = [d for d in range(lo, hi) if fundamental(d)]
    ps = list(primerange(lo, hi))
    rng = np.random.default_rng(0)
    ds = sorted(rng.choice(ds, n, replace=False).tolist()); ps = sorted(rng.choice(ps, n, replace=False).tolist())
    jobs = [('real', int(d)) for d in ds] + [('cplx', int(p)) for p in ps]
    out = []
    with Pool(4) as P:
        for k, r in enumerate(P.imap_unordered(zeros_of, jobs)):
            out.append(r)
            if k % 20 == 0: print(k, r[0], r[1], [round(x, 3) for x in r[3]][:4], flush=True)
    json.dump(out, open('k2_families.json', 'w'))
    print('done')
