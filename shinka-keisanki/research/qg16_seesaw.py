# シーソー：m_ν ≈ m_D²/M_R。大気ニュートリノの振動から最も重いニュートリノは m₃ ≥ √Δm²_atm
# m_D をトップと同じ湯川（174 GeV）や他のフェルミオンにとったとき、M_R はどこを指すか
import numpy as np
dm_atm=2.51e-3; dm_sol=7.42e-5   # eV²（NuFIT の目安、正順序）
m3=np.sqrt(dm_atm); m2=np.sqrt(dm_sol)
print(f"正順序で最も軽いのが 0 なら m₂ = {m2*1e3:.1f} meV、m₃ = {m3*1e3:.1f} meV、和 = {(m2+m3)*1e3:.1f} meV（宇宙論の上限 ≈ 120 meV、DESI ≈ 70 meV）")
for name,mD in [("トップ（174 GeV）",174.0),("b（4.2 GeV）",4.2),("τ（1.78 GeV）",1.78),("電子（0.511 MeV）",0.511e-3)]:
    MR=mD**2/(m3*1e-9)
    print(f"  m_D = {name:18s}: M_R = m_D²/m₃ = {MR:.2e} GeV")
print("比較：M_GUT ≈ 1–2e16 GeV（㉞）、換算プランク 2.4e18 GeV")
# 正確な固有値との比（Lean の上下限の数値確認）
m,M=174.0,6.0e14
lam=(M-np.sqrt(M**2+4*m**2))/2  # 桁落ちするので有理化した式で
lam2=-2*m**2/(M+np.sqrt(M**2+4*m**2))
print(f"固有値（有理化）{lam2:.6e}、m²/M = {-m**2/M:.6e}、相対差 {abs(lam2+m**2/M)/(m**2/M):.1e}（上限 m²/M² = {m**2/M**2:.1e}）")
print(f"素朴な式 (M−√(M²+4m²))/2 は倍精度で {lam:.3e}（桁落ち）")
