# 臨界点（Λ = 0）で選択なしの突然変異（フェラー拡散）だけ：点から出発
# 印つきの最後の断面の平均 E[L_t] = 2t、印を外す（重み 1/L）と 1/E[1/L_t] = t
# 「量子重力自由研究」第2回の厳密解 ⟨l(t)⟩ = t + 1（幾何分布）と同じ傾き・同じ形（指数分布）になるはず
import numpy as np
rng=np.random.default_rng(11); N=400000
for t in [1,2,4,8,16]:
    X=t*rng.noncentral_chisquare(4,1e-12,N); L=X/2
    w=1/L; unm=np.sum(w*L)/np.sum(w); cv=np.sqrt(np.sum(w*L**2)/np.sum(w)-unm**2)/unm
    print(f"t={t:>2}: 印つき E[L]={L.mean():7.3f}（2t={2*t}）  印なし ⟨L⟩={unm:7.3f}（t={t}）  印なしの変動係数 {cv:.3f}（指数分布なら 1）")
