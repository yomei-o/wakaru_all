# 素数の気体（primon gas）：ζ(β) = 分配関数の数値確認
import numpy as np, mpmath as mp
from sympy import primerange
mp.mp.dps = 30
N = 2_000_000
# 1) ボース版：Σ n^-β = ζ(β)、平均エネルギー <E> = -ζ'/ζ（E_n = ln n）
for b in [3, 2, 1.5, 1.2, 1.1, 1.05]:
    E = -mp.diff(mp.zeta, b) / mp.zeta(b)
    print(f"boson beta={b}: zeta={float(mp.zeta(b)):.6f}  <E>={float(E):.4f}  1/(b-1)={1/(b-1):.4f}  diff={float(E)-1/(b-1):.5f}")
# Euler 定数との差: <E> - 1/(β-1) -> -γ ?  (ζ'/ζ = -1/(s-1) + γ + ...)
print("Euler gamma", float(mp.euler))
# 2) 各素数の占有数はボース分布 1/(p^β - 1)：独立な幾何分布でサンプリングして確認
rng = np.random.default_rng(1)
b = 2.0
ps = np.array(list(primerange(2, 2000)))
S = 200000
occ = rng.geometric(1 - ps[None, :20].astype(float) ** -b, size=(S, 20)) - 1
print("occupation p=2,3,5,7 sampled", occ.mean(0)[:4], " BE", 1 / (ps[:4].astype(float) ** b - 1))
# n = Π p^k の分布が n^-β/ζ(β) になるか（小さい n のみ、他の素数も含めて）
occ_all = rng.geometric(1 - ps[None, :].astype(float) ** -b, size=(S, len(ps))) - 1
logn = (occ_all * np.log(ps)[None, :]).sum(1)
n = np.round(np.exp(logn)).astype(np.int64)
for k in [1, 2, 3, 4, 6, 12]:
    print(f"P(n={k}) sampled {np.mean(n == k):.5f}  exact {k**-b / float(mp.zeta(b)):.5f}")
# 3) フェルミ版：平方因子のない数だけ、Σ = ζ(β)/ζ(2β)。(-1)^F = μ(n)、Σ μ n^-β = 1/ζ(β)
mu = np.ones(N + 1, dtype=np.int8); sq = np.ones(N + 1, dtype=bool)
for p in primerange(2, N + 1):
    mu[p::p] *= -1
    sq[p * p::p * p] = False
mu[~sq] = 0; mu[0] = 0
nn = np.arange(N + 1, dtype=float); nn[0] = 1
for b in [3, 2, 1.5]:
    w = nn ** -b; w[0] = 0
    print(f"fermion beta={b}: sum_sqfree={w[sq].sum() - 0:.8f} zeta/zeta2={float(mp.zeta(b)/mp.zeta(2*b)):.8f} | witten sum mu={np.sum(mu*w):.8f} 1/zeta={float(1/mp.zeta(b)):.8f}")
# 平方因子のない数の割合 = 6/π² (= 1/ζ(2))
print("squarefree density", (sq[1:].sum()) / N, 6 / np.pi**2)
# 4) Witten 指数 Σ_{n≤x} μ(n)（メルテンス関数）は小さい：ボース・フェルミの打ち消し
M = np.cumsum(mu)
for x in [10**3, 10**4, 10**5, 10**6, 2 * 10**6]:
    print(f"Mertens M({x}) = {M[x]}  |M|/sqrt(x) = {abs(M[x]) / np.sqrt(x):.3f}")
# 5) ボース = フェルミ × 平方数：すべての n は「平方因子のない数 q」×「平方数 m²」にただ一通り
#    占有数で書けば k = (k mod 2) + 2·⌊k/2⌋ ── ζ(β) = [ζ(β)/ζ(2β)] · ζ(2β)
X = 10**6; cnt = np.zeros(X + 1, dtype=np.int32)
for m_ in range(1, int(X**0.5) + 1):
    q = np.arange(1, X // (m_ * m_) + 1)
    q = q[sq[q]]
    cnt[q * m_ * m_] += 1
print("every n<=1e6 decomposes uniquely:", bool(np.all(cnt[1:] == 1)))
# 6) 超対称な打ち消し：Σ_{d|n} μ(d) = [n=1]（ボース ζ × (−1)^F つきフェルミ 1/ζ = 1）
Y = 10**5; conv = np.zeros(Y + 1, dtype=np.int64)
for d in range(1, Y + 1):
    if mu[d]: conv[d::d] += mu[d]
print("sum_{d|n} mu(d) = [n=1]:", conv[1], bool(np.all(conv[2:] == 0)))
