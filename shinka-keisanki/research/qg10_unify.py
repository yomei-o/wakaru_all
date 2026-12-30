# 結合定数の統一（1 ループ）：α_i⁻¹(μ) = α_i⁻¹(M_Z) − b_i/(2π) ln(μ/M_Z)
# 入力（M_Z = 91.1876 GeV）：α_em⁻¹ = 127.95、sin²θ_W = 0.23122、α_s = 0.1180 ± 0.0009
import numpy as np
MZ=91.1876; aem=127.95; s2=0.23122; as_=0.1180
a=np.array([0.6*(1-s2)*aem, s2*aem, 1/as_])           # α1（GUT 規格化）、α2、α3 の逆数
b={'標準模型':np.array([41/10,-19/6,-7]),'超対称（MSSM）':np.array([33/5,1,-3])}
print("M_Z での α_i⁻¹ =",np.round(a,3))
Bexp=(a[2]-a[1])/(a[1]-a[0])
dB=(1/(as_+0.0009)-1/as_)/(a[1]-a[0])
print(f"B 検定：測定 B = (α3⁻¹−α2⁻¹)/(α2⁻¹−α1⁻¹) = {Bexp:.4f} ± {abs(dB):.4f}")
for k,bb in b.items():
    B=(bb[2]-bb[1])/(bb[1]-bb[0]); print(f"  {k}: B = (b3−b2)/(b2−b1) = {B:.4f}")
print()
for k,bb in b.items():
    # 1 と 2 が交わる点、そこでの 3 とのずれ
    t12=2*np.pi*(a[0]-a[1])/(bb[0]-bb[1]); M12=MZ*np.exp(t12); g12=a[0]-bb[0]*t12/(2*np.pi)
    a3=a[2]-bb[2]*t12/(2*np.pi)
    t23=2*np.pi*(a[1]-a[2])/(bb[1]-bb[2]); M23=MZ*np.exp(t23)
    print(f"{k}: α1 = α2 の点 {M12:.3e} GeV（α⁻¹ = {g12:.2f}）、そこでの α3⁻¹ = {a3:.2f}（ずれ {a3-g12:+.2f}）、α2 = α3 の点 {M23:.3e} GeV")
# 統一点の上限との比較
bb=b['超対称（MSSM）']; t=2*np.pi*(a[0]-a[1])/(bb[0]-bb[1]); MG=MZ*np.exp(t); aG=1/(a[0]-bb[0]*t/(2*np.pi)); g=np.sqrt(4*np.pi*aG)
Mpl=1.22089e19; Mred=Mpl/np.sqrt(8*np.pi)
print(f"\nMSSM の統一点 M_GUT = {MG:.2e} GeV、α_GUT = 1/{1/aG:.2f}、g = {g:.3f}")
print(f"  磁荷版の弱い重力予想 Λ ≲ g M_Pl（換算）= {g*Mred:.2e} GeV  → M_GUT はその {MG/(g*Mred):.4f} 倍")
for N,lab in [(118,'標準模型の自由度 118（スカラー換算の目安）'),(244,'MSSM の自由度 244'),(244+2*24*4+2*5*4+400,'MSSM ＋ SU(5) の重い場の目安 ~ 800')]:
    print(f"  種の上限 Λ ≤ 3.26 M_Pl/√N（{lab}）= {3.26*Mpl/np.sqrt(N):.2e} GeV → M_GUT はその {MG/(3.26*Mpl/np.sqrt(N)):.4f} 倍")
# 陽子の寿命の目安 τ ≈ M_X⁴/(α_GUT² m_p⁵)
mp=0.938; hbar=6.582e-25; yr=3.156e7
for MX,lab in [(MG,'MSSM'),(MZ*np.exp(2*np.pi*(a[0]-a[1])/(41/10+19/6)),'標準模型（α1=α2 の点）')]:
    al=aG if lab=='MSSM' else 1/(a[0]-(41/10)*np.log(MX/MZ)/(2*np.pi))
    tau=MX**4/(al**2*mp**5)*hbar/yr
    print(f"  陽子の寿命の目安（{lab}、M_X = {MX:.1e}）: {tau:.1e} 年（Super-K の下限 p→e⁺π⁰ は 2.4e34 年）")
