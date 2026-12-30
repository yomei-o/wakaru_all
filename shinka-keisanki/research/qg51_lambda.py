# 暗黒エネルギーは「宇宙の記憶容量」で決まるか：真空のエネルギーの 10¹²⁰ のずれと、地平線のビット数
import numpy as np
hbar=1.054571817e-34; c=2.99792458e8; G=6.67430e-11; kB=1.380649e-23
GeV=1.602176634e-10; hbarc=0.1973269804e-15  # GeV·m
H0=67.4e3/3.0857e22; OmL=0.685
MPl=np.sqrt(hbar*c/G)*c**2/GeV   # GeV
rho_c_J=3*H0**2*c**2/(8*np.pi*G)            # J/m³
rho_c=rho_c_J/GeV*hbarc**3                  # GeV⁴
rho_L=OmL*rho_c
print(f"(1) 観測：H0 = 67.4 km/s/Mpc、臨界密度 {rho_c_J:.2e} J/m³ = {rho_c:.2e} GeV⁴、暗黒エネルギー ρ_Λ = {rho_L:.2e} GeV⁴（= ({rho_L**0.25*1e12:.2f} meV)⁴）")
print(f"(2) 素朴な見積もり（プランクのマス目まで真空のゆらぎを足す）ρ ~ M_Pl⁴ = {MPl**4:.2e} GeV⁴ → 比 {rho_L/MPl**4:.1e}（約 {-np.log10(rho_L/MPl**4):.0f} 桁のずれ）")
for lab,E in [("電弱 246 GeV",246.0),("QCD 0.3 GeV",0.3),("ニュートリノ 0.05 eV",0.05e-9)]:
    print(f"    切り捨てを {lab} にすると E⁴ = {E**4:.1e}、比 {rho_L/E**4:.1e}")
RH=c/H0; lp=np.sqrt(hbar*G/c**3)
S=np.pi*RH**2/lp**2   # = A/(4 l_p²)
print(f"(3) ハッブル地平線（半径 c/H0 = {RH:.2e} m）の面積 / 4 = エントロピー S = {S:.2e} nats = {S/np.log(2):.2e} ビット")
H0_GeV=H0*hbar/GeV
print(f"(4) 有限の記憶容量からの上限（コーエン–カプラン–ネルソン 1999）：箱の大きさ L のエネルギーが、同じ大きさのブラックホールを超えない → ρ ≤ (3/8π) M_Pl² / L²")
rho_CKN=3*MPl**2*H0_GeV**2/(8*np.pi)
print(f"    L = c/H0 で ρ_CKN = {rho_CKN:.2e} GeV⁴（= 臨界密度）、観測 ρ_Λ との比 {rho_L/rho_CKN:.3f}")
print(f"    同じことを記憶容量で：ρ = (3/8) M_Pl⁴ / S = {3/8*MPl**4/S:.2e} GeV⁴")
print(f"(5) 宇宙が始まってから今までに行えた演算の数（ロイドの見積もり ~ E t/ħ）：E = ρ_c × 体積、t = 1/H0")
E=rho_c_J*4/3*np.pi*RH**3; ops=2*E/(np.pi*hbar)*(1/H0)
print(f"    {ops:.1e} 回（記憶 {S/np.log(2):.1e} ビットと同じ程度：どちらも (R_H/l_p)² ~ {(RH/lp)**2:.1e}）")
print("(6) ただし：ハッブル半径を使うと暗黒エネルギーが物質と同じように薄まり（w = 0）、加速膨張にならない（Hsu 2004）。")
print("    未来の事象の地平線を使う Li (2004) の模型は w ≈ −1 に近いが、観測とは完全には決着していない")
print("(7) Li の模型（ρ = 3c² M_Pl²/(8π L²)、L = 未来の事象の地平線）の状態方程式 w = −1/3 − (2/3)√Ω_de / c")
for cc in [0.8,1.0,1.2]: print(f"    c = {cc}: w(今) = {-1/3-2/3*np.sqrt(OmL)/cc:.3f}（宇宙定数は −1）")
print("(8) 偶然？ ρ_Λ^(1/4) = 2.24 meV は、ニュートリノの質量の差 √Δm²_sol = 8.6 meV と同じ桁")
