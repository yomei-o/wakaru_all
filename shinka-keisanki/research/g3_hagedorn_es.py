# ハゲドン温度 = ボルツマン選択が「どこにも集まれない」温度
# 整数 1..N にエネルギー ln n、重み n^-β（ES のボルツマン重み e^{-b f} で f = ln n）
import numpy as np
for beta in [0.5, 0.9, 1.0, 1.1, 1.5, 2.0]:
    row = []
    for N in [10**3, 10**5, 10**7]:
        n = np.arange(1, N + 1, dtype=float); w = n ** -beta; w /= w.sum()
        row.append((w[:10].sum(), (w * np.log(n)).sum()))
    s = '  '.join(f'N=1e{int(np.log10(N))}: P(n<=10)={a:.3f} <lnn>={e:.2f}' for (a, e), N in zip(row, [10**3, 10**5, 10**7]))
    print(f'beta={beta}: {s}')
# 状態密度：E 以下の状態数 = e^E（エントロピー S(E) = E）→ 温度 1/β_H = dE/dS = 1
# 比較：REM（K 個の正規乱数）は S(E) = ln K - E^2/2 → 凍結 b_c = sqrt(2 ln K)
# 素数だけ（1 粒子状態）：π(e^E) ~ e^E/E → Σ p^-β も β=1 で発散（Σ1/p = lnln）
from sympy import primerange
ps = np.array(list(primerange(2, 10**7)), dtype=float)
for X in [10**3, 10**5, 10**7]:
    print(f'sum_(p<={X}) 1/p = {np.sum(1/ps[ps <= X]):.4f}   lnln X + 0.2615 = {np.log(np.log(X)) + 0.2615:.4f}')
