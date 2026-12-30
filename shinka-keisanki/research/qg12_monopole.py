# 統一理論の帰結：(1) 統一点での sin²θ_W = 3/8 から、M_Z での sin²θ_W を予言する
# (2) 磁気単極子の質量 M ≈ M_X/α_GUT と、それがブラックホールにならない条件
import numpy as np
MZ=91.1876; aem=127.95; as_=0.1180; s2_meas=0.23122
b={'標準模型':np.array([41/10,-19/6,-7]),'MSSM':np.array([33/5,1,-3])}
for k,bb in b.items():
    # 一点で交わる条件 (a3−a2)(b2−b1) = (a2−a1)(b3−b2) を sin²θ = x について解く（a は x の一次式）
    a3=1/as_
    f=lambda x:(a3-x*aem)*(bb[1]-bb[0])-(x*aem-0.6*(1-x)*aem)*(bb[2]-bb[1])
    x=-f(0)/(f(1)-f(0))
    a1=0.6*(1-x)*aem; a2=x*aem; t=2*np.pi*(a1-a2)/(bb[0]-bb[1]); MG=MZ*np.exp(t); aG=1/(a1-bb[0]*t/(2*np.pi))
    print(f"{k}: 予言 sin²θ_W(M_Z) = {x:.4f}（測定 {s2_meas}、ずれ {x-s2_meas:+.4f}）  M_GUT = {MG:.2e} GeV、α_GUT = 1/{1/aG:.1f}")
    # 統一点での sin²θ は 3/8 になっているか
    a1G=a1-bb[0]*t/(2*np.pi); a2G=a2-bb[1]*t/(2*np.pi)
    # sin²θ = α_em/α2 = (3/5 α1⁻¹ … ) ：sin²θ = α2⁻¹ /(α2⁻¹ + (5/3) α1⁻¹)… 統一点で α1 = α2 なら 1/(1+5/3) = 3/8
    print(f"   統一点での sin²θ = {a2G/(a2G+5/3*a1G):.4f}（3/8 = 0.375）")
Mpl=1.22089e19
MX=2.0e16; aG=1/24.3
Mmon=MX/aG
print(f"\n磁気単極子：M ≈ M_X/α_GUT = {Mmon:.1e} GeV、芯の大きさ ≈ 1/M_X")
rs_over_core=2*Mmon*MX/Mpl**2
print(f"  シュヴァルツシルト半径 / 芯の大きさ = 2 G M M_X = {rs_over_core:.2e}  （1 を超えたらブラックホール）")
print(f"  ブラックホールにならない条件 M_X ≲ √(α_GUT/2) M_Pl = {np.sqrt(aG/2)*Mpl:.2e} GeV、実際の M_X はその {MX/(np.sqrt(aG/2)*Mpl):.3f} 倍")
alpha=1/137.036
print(f"\nディラックの量子化 e g = 2π n：最小の磁荷 g = 2π/e、g²/4π = 1/(4α) = {1/(4*alpha):.2f}（電荷の約 68.5 倍）")
