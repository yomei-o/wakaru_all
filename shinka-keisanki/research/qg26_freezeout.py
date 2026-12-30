# 重い粒子どうしは出会えない：凍結（フリーズアウト）、ユニタリティ上限、単極子問題
# ボルツマン方程式 dY/dx = −(λ/x²)(Y² − Y_eq²)、x = m/T、λ = s⟨σv⟩/H at T = m = √(π/45)·g*^(1/2)·m·M_Pl·⟨σv⟩
# Y_eq = 0.145 (g/g*) x^(3/2) e^(−x)。Ω h² = m Y∞ s0 / (ρ_c/h²)
import numpy as np
MPl=1.22e19; gs=100.0; g=2.0
s0=2891.2; rhoc=1.0537e-5  # cm⁻³, GeV cm⁻³ /h²
GeV2_to_cm3s=1.167e-17     # 1 GeV⁻² × c → cm³/s
def Yinf(m,sv):  # sv in GeV⁻²
    lam=np.sqrt(np.pi/45)*np.sqrt(gs)*m*MPl*sv
    Yeq=lambda x: 0.145*(g/gs)*x**1.5*np.exp(-x)
    x=1.0; Y=Yeq(x); 
    # 硬い方程式なので、W = ln Y で陰的に進める
    while x<1000:
        h=min(0.01*x,1.0); xn=x+h; ye=Yeq(xn)
        # 陰的オイラー：Y_n = Y + h(−λ/x²)(Y_n² − ye²) を二次方程式で解く
        a=h*lam/xn**2; Y=(-1+np.sqrt(1+4*a*(Y+a*ye**2)))/(2*a); x=xn
    return Y
def Omega(m,sv): return m*Yinf(m,sv)*s0/rhoc
print("(1) 凍結：Ω h² は質量にほとんどよらず、⟨σv⟩ で決まる（m = 100 GeV〜10 TeV）")
for sv_cm in [1e-26,2.2e-26,1e-25]:
    sv=sv_cm/GeV2_to_cm3s
    print(f"  ⟨σv⟩ = {sv_cm:.1e} cm³/s : "+"  ".join(f"m={m:g}: Ωh²={Omega(m,sv):.3f}" for m in [100,1000,10000]))
print("\n(2) 重いと出会えない：ユニタリティで決まる最大の ⟨σv⟩ ≈ 4π/(m² v)、v ≈ √(6/x_f) ≈ 0.3 として")
for m in [1e3,1e4,1e5,3e5,1e6,1e7]:
    sv=4*np.pi/(m**2*0.3); print(f"  m = {m:8.0e} GeV : ⟨σv⟩_max = {sv*GeV2_to_cm3s:.2e} cm³/s, Ω h² ≥ {Omega(m,sv):.3g}")
lo,hi=np.log(1e4),np.log(1e7)
for _ in range(40):
    mid=(lo+hi)/2; m=np.exp(mid)
    if Omega(m,4*np.pi/(m**2*0.3))<0.12: lo=mid
    else: hi=mid
print(f"  Ω h² = 0.12（観測）を超えない最大の質量 ≈ {np.exp(lo):.2e} GeV（Griest–Kamionkowski の上限、目安）")
print("\n(3) GUT 単極子（㉝、M = 5e17 GeV）")
M=5e17; Tc=1e16
for lab,nY in [("キッブル機構（地平線 1 個に 1 個）：n/s ~ (T_c/M_Pl)³",(Tc/MPl)**3)]:
    print(f"  {lab}: n/s = {nY:.1e} → Ω h² ≈ {M*nY*s0/rhoc:.1e}")
print(f"  Ω h² < 0.12 から n/s < {0.12*rhoc/(s0*M):.1e}、パーカー限界（銀河磁場が消えない）からは n/s ≲ 1e-25 程度 → 何十桁も多すぎる＝単極子問題")
print("\n(4) 衝突の頻度 Γ = n σ v、熱平衡での速さ v = √(3T/m)：同じ温度・同じ σ なら Γ ∝ m^(-1/2)")
for m in [1,100,1e4,1e16]:
    print(f"  m = {m:8.0e} GeV, T = 1 GeV : v/c = {min(np.sqrt(3/m),1):.2e}")
