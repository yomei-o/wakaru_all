# 陽子崩壊 p → e⁺π⁰（次元 6、X ボソン交換）の寿命を、2 ループの統一点（番外㉞）から見積もる
# Γ = m_p/(32π) (1−m_π²/m_p²)² A_R² (g²/M_X²)² [ (1+|V_ud|²)² W_L² + W_R² ]
# W ≈ 0.131 GeV²（格子 QCD の行列要素の目安）、A_R ≈ 2.5（短距離の増強の目安）、M_X = M_GUT と置く
import numpy as np
exec(open('qg13_twoloop.py',encoding='utf-8').read().split('print(f"測定')[0])
mp,mpi,Vud,W,AR=0.938272,0.134977,0.974,0.131,2.5
hbar_s=6.582e-25; yr=3.156e7
def tau(MX,aG):
    g2=4*np.pi*aG
    G=mp/(32*np.pi)*(1-mpi**2/mp**2)**2*AR**2*(g2/MX**2)**2*((1+Vud**2)**2*W**2+W**2)
    return hbar_s/G/yr
SK=2.4e34; HK90=1.0e35; HK3s=(5e34,8e34)
print(f"Super-K の下限 {SK:.1e} 年、ハイパーカミオカンデ 10 年の 90% 感度 ≈ {HK90:.0e} 年、3σ 発見 ≈ 5〜8e34 年")
print(f"{'M_S':>9} {'α_s 予言':>9} {'M_GUT':>10} {'α_GUT⁻¹':>8} {'τ(p→e⁺π⁰) 年':>14}")
rows=[]
for MS in [MZ,1e3,2.5e3,1e4,3e4,1e5]:
    a,MG,aG=predict(MS,2); t=tau(MG,aG); rows.append((MS,a,MG,1/aG,t))
    print(f"{MS:9.2e} {a:9.4f} {MG:10.2e} {1/aG:8.2f} {t:14.2e}",flush=True)
MS,a,MG,ai,t=rows[2]
print(f"\nα_s が測定と合う M_S ≈ 2.5 TeV では τ ≈ {t:.1e} 年 = Super-K 下限の {t/SK:.0f} 倍、HK 90% 感度の {t/HK90:.1f} 倍")
print(f"M_X を M_GUT の 1/2〜2 倍に振ると τ は {t/16:.1e}〜{t*16:.1e} 年（M⁴ なので 16 倍ずつ）")
Mreach=MG*(HK90/t)**0.25
print(f"HK の 90% 感度に入るには M_X ≲ {Mreach:.2e} GeV（α_GUT を固定）")
