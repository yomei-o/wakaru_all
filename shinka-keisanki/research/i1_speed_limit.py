# 選択の速度制限（定理）：K 個の独立なガウス標本から「どれを選ぶか」をどう決めても、
#   選ばれた標本の分布 Q は dQ/dP ≤ K（和集合の上界）→ KL(Q‖P) ≤ ln K
#   ドンスカー–ヴァラダン（ギブスの変分原理）＋ガウス：E_Q[<u,ε>] ≤ √(2 KL(Q‖P))（|u| = 1）
#   → ES の 1 ステップの期待移動は、どの方向にも σ√(2 KL) ≤ σ√(2 ln K) を超えない
import numpy as np
rng = np.random.default_rng(0)
print('K    greedy E[max z]   sqrt(2 lnK)   ratio')
for K in [2, 4, 16, 64, 256, 1024, 4096]:
    m = rng.standard_normal((200000 if K < 1024 else 40000, K)).max(1).mean()
    print(f'{K:5d}   {m:.4f}         {np.sqrt(2*np.log(K)):.4f}       {m/np.sqrt(2*np.log(K)):.3f}')
# ボルツマン重み w ∝ e^{b z}：選ばれた z の分布 Q_z の KL をヒストグラムで推定し、E_Q[z] / √(2KL) を測る
def kl_hist(zsel, wts):
    edges = np.linspace(-6, 9, 301); h, _ = np.histogram(zsel, edges, weights=wts, density=True)
    c = (edges[1:] + edges[:-1]) / 2; dz = edges[1] - edges[0]; p = np.exp(-c**2 / 2) / np.sqrt(2 * np.pi)
    m = h > 0
    return np.sum(h[m] * np.log(h[m] / p[m])) * dz
print('\nBoltzmann selection (K samples, weight e^{b z}):  E_Q[z]   sqrt(2KL)   ratio   (ln K)')
for K in [16, 256]:
    for b in [0.5, 1, 2, 3, 5]:
        Z = rng.standard_normal((100000, K)); W = np.exp(b * (Z - Z.max(1, keepdims=True))); W /= W.sum(1, keepdims=True)
        EQ = (W * Z).sum(1).mean(); KL = kl_hist(Z.ravel(), W.ravel() / len(Z))
        print(f'K={K:4d} b={b:3}:  {EQ:.4f}   {np.sqrt(2*KL):.4f}   {EQ/np.sqrt(2*KL):.3f}   KL={KL:.3f} (lnK={np.log(K):.3f})')
# 物理への写像：調和トラップ U = ½κx²、熱揺らぎ σ² = kT/κ。K 回の揺らぎから最良を選んで中心を動かす「デーモン」
#   得られるエネルギー ½κΔ² ≤ ½κ σ² · 2 ln K = kT ln K  ── ジラードの kT ln K（ln K ナットの情報）と同じ
for K in [2, 16, 256]:
    m = rng.standard_normal((200000, K)).max(1).mean()
    print(f'demon K={K}: gain/kT = {0.5*m**2:.4f}  <=  ln K = {np.log(K):.4f}')
