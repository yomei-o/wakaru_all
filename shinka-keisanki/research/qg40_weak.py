# 弱い力：2 成分の換算表に「全体の既定値（ヒッグス）」が入ると、届く距離が短くなる
import numpy as np
print("(1) 3 次元格子で点源の場：(∇² − M²) φ = −δ。M = 0（光子）と M > 0（W ボソン）")
N=61; c=N//2
for M in [0.0,0.15,0.4]:
    phi=np.zeros((N,N,N)); src=np.zeros_like(phi); src[c,c,c]=1
    for it in range(4000):
        phi[1:-1,1:-1,1:-1]=(phi[2:,1:-1,1:-1]+phi[:-2,1:-1,1:-1]+phi[1:-1,2:,1:-1]+phi[1:-1,:-2,1:-1]+phi[1:-1,1:-1,2:]+phi[1:-1,1:-1,:-2]+src[1:-1,1:-1,1:-1])/(6+M*M)
    s=" ".join(f"{phi[c+r,c,c]*4*np.pi*r:.3f}" for r in [2,5,10,20])
    print(f"  M = {M}: 4πr·φ（r = 2, 5, 10, 20）= {s}  （1/r なら一定、湯川なら e^(−Mr) で減る：e^(−20M) = {np.exp(-20*M):.3f}）")
print("\n(2) 既定値 v = 246 GeV と結合から質量（木のレベル）")
g=0.652; gp=0.357; v=246.22
mW=g*v/2; mZ=np.sqrt(g*g+gp*gp)*v/2; s2=gp*gp/(g*g+gp*gp); e=g*gp/np.sqrt(g*g+gp*gp)
print(f"  m_W = g v/2 = {mW:.1f} GeV（測定 80.37）、m_Z = √(g²+g′²) v/2 = {mZ:.1f} GeV（測定 91.19）、sin²θ_W = {s2:.3f}、e = {e:.4f}（α = {e*e/(4*np.pi):.5f} ≈ 1/{4*np.pi/(e*e):.1f}）")
print(f"  光子の質量 0：既定値が電荷 0 の向きを向くので、その組み合わせの換算は自由なまま")
hbarc=1.97327e-16  # GeV·m
print(f"  届く距離 ħc/m_W = {hbarc/mW:.2e} m（陽子の大きさの約 1/350）")
GF=np.sqrt(2)*g*g/(8*mW**2); print(f"  フェルミ定数 G_F = √2 g²/(8 m_W²) = {GF:.4e} GeV⁻²（測定 1.1664e-5）")
print("\n(3) 「弱い」のは結合が小さいからではなく、遠くまで届かないから：運動量 q での相手との結びつき")
a_em=1/137.036; a2=g*g/(4*np.pi)
for q in [0.001,1,10,80,300,1000]:
    print(f"  q = {q:7g} GeV: 弱 α₂/(q² + m_W²) = {a2/(q*q+mW*mW):.2e}、電磁 α/q² = {a_em/(q*q):.2e}、比 {a2/(q*q+mW*mW)/(a_em/(q*q)):.2e}")
print(f"  高いエネルギーでは α₂/α = {a2/a_em:.2f}：弱い力は電磁気より強い")
