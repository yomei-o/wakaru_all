# ATG の「値段」（ブログ紹介の定理 1.1）：k 地点で共有する 1 ビットの値段 = 点の凸包の平均幅（線分はその長さに規格化）
# 平均幅 = ランダムな方向での「幅」の平均 = ガウスでぼかした max − min ── ES と同じ形の量
import numpy as np
rng = np.random.default_rng(0)
def price(P, n=400000):
    P = np.asarray(P, float); g = rng.standard_normal((n, P.shape[1]))
    pr = g @ P.T
    return (pr.max(1) - pr.min(1)).mean() / np.sqrt(2 / np.pi)     # E|g_1| = √(2/π) で割る（線分 → 長さ）
seg = [[0, 0], [3, 0]]
tri = [[0, 0], [4, 0], [0, 3]]
print('segment length 3 -> price', round(price(seg), 4))
print('triangle 3-4-5: shared bit', round(price(tri), 4), ' half perimeter', 6.0, ' three wires (sum of sides)', 12.0)
sq = [[0, 0], [1, 0], [1, 1], [0, 1]]
print('unit square: shared', round(price(sq), 4), ' half perimeter 2 ; regular tetra edge 1 (3D):', round(price([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]) / (2*np.sqrt(2)), 4))
# K 個の地点がランダム（d 次元ガウス）：値段 ≈ √(π/2)·2·E[max of K gaussians] ~ √(2π)·√(2 ln K)
print('\nK random gaussian sites (d=50): price  vs  sqrt(2pi)*E[max_K z]  vs sqrt(2pi)*sqrt(2lnK)')
for K in [2, 4, 16, 64, 256, 1024]:
    P = rng.standard_normal((K, 50)) / np.sqrt(50) * np.sqrt(50)   # 各点は N(0, I)
    pz = price(P, 20000)
    z = rng.standard_normal((200000, K)).max(1).mean()
    print(f'K={K:5d}  price={pz:8.3f}   sqrt(2pi)E[max]={np.sqrt(2*np.pi)*z:8.3f}   sqrt(2pi)sqrt(2lnK)={np.sqrt(2*np.pi)*np.sqrt(2*np.log(K)):8.3f}')
# ES の d_eff との関係：E[g^T H g] = tr H、Var = 2 tr H² → d_eff = (trH)²/trH² = 2·mean²/var
lam = np.array([10, 5, 1, 1, 0.5, 0.1, 0.1, 0.1])
g = rng.standard_normal((400000, len(lam))); q = (g**2 * lam).sum(1)
print('\nd_eff =', lam.sum()**2 / (lam**2).sum(), '  2*mean^2/var of g^T H g =', 2 * q.mean()**2 / q.var())
