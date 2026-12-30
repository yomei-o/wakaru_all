# 表（重力の場）の波：何通りの揺れ方が残るか、そして連星パルサーはどれだけ縮むか
import numpy as np, itertools
def count(d):
    eta=np.diag([-1.]+[1.]*(d-1)); k=np.zeros(d); k[0]=1; k[-1]=1   # 光の向き（null）
    idx=[(a,b) for a in range(d) for b in range(a,d)]; n=len(idx)
    def H(vec):
        h=np.zeros((d,d))
        for v,(a,b) in zip(vec,idx): h[a,b]=h[b,a]=v
        return h
    ku=eta@k   # 添字を上げた k（η は自分の逆）
    def ricci(h):   # 線形化リッチ（平面波 e^{ikx}、−2R_{μν}/(-1) の形の係数）：k^ρ k_μ h_{ρν} + k^ρ k_ν h_{ρμ} − k_μ k_ν h − k² h_{μν}
        tr=np.einsum('ab,ab',eta,h); k2=k@ku
        A=np.outer(k,ku@h); return A+A.T-np.outer(k,k)*tr-k2*h
    M=np.array([ricci(H(e))[np.triu_indices(d)] for e in np.eye(n)]).T
    ker=n-np.linalg.matrix_rank(M,tol=1e-9)
    G=np.array([ (np.outer(k,xi)+np.outer(xi,k))[np.triu_indices(d)] for xi in np.eye(d)]).T
    gauge=np.linalg.matrix_rank(G)
    # 付け直しの自由を除いた後で、さらに「付け直しで消せない」残りの数 = ker − (ゲージで作れる解の数)。ここで ker には純ゲージも含まれる
    return n,ker,gauge,ker-gauge
print("(1) 時空の次元 d：表の成分の数、真空の方程式を満たす平面波の数、そのうち付け直し（座標のゲージ）だけのもの、本物の揺れ方")
for d in [3,4,5,6]:
    n,ker,g,phys=count(d); print(f"  d = {d}: 成分 {n}、方程式の解 {ker}、ゲージ {g}、本物の偏光 {phys}（公式 d(d−3)/2 = {d*(d-3)//2}）")
print("  電磁気（62 の換算表、ベクトル）は d − 2 通り：d = 4 で 2（光の 2 つの偏光）")
print("\n(2) 連星パルサー PSR B1913+16：重力波でエネルギーを失い、公転周期が縮む（ピーターズ–マシューズ 1963）")
G=6.67430e-11; c=2.99792458e8; Msun=1.98847e30
m1,m2=1.4398*Msun,1.3886*Msun; Pb=0.322997448918*86400; e=0.6171334
f=(1+73/24*e**2+37/96*e**4)/(1-e**2)**3.5
dP=-192*np.pi*G**(5/3)/(5*c**5)*(Pb/(2*np.pi))**(-5/3)*f*m1*m2/(m1+m2)**(1/3)
print(f"  予言 dP/dt = {dP:.4e}（離心率の増幅 f(e) = {f:.2f}）")
print("  観測（銀河の加速度を補正後）：(−2.398 ± 0.004) × 10⁻¹²（Weisberg & Huang 2016、予言との比 0.9983 ± 0.0016）")
yr=3.15576e7; print(f"  1 年で周期が {dP*yr*1e6:.1f} μs 縮む")
for T in [10,20,30,40]:
    print(f"  観測を始めて {T} 年後、近星点の通過の累積のずれ ½(Ṗ/P)T² = {0.5*abs(dP)/Pb*(T*yr)**2:.1f} 秒（有名な放物線の図）")
