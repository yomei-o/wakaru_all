# シャポシュニコフ–ヴェッテリッヒの予言：重力の漸近的安全性で λ(M_Pl) ≈ 0 かつ β_λ ≈ 0 なら m_h が決まる
# 1 ループの走り（qg17）で λ(M_Pl) = 0 になる λ(m_t) を逆算し、m_h ≈ v √(2λ) に換算する
import numpy as np
exec(open('qg17_vacuum.py',encoding='utf-8').read().split('print("1 ループ')[0])
v=246.22
def lam_pl(l0,yt): return run(lam0=l0,yt0=yt,n=3000)[-1][1][0]
for lab,yt in [("y_t −1%",0.9369*0.99),("中心",0.9369),("y_t +1%",0.9369*1.01)]:
    lo,hi=0.05,0.3
    for _ in range(40):
        m=(lo+hi)/2
        if lam_pl(m,yt)<0: lo=m
        else: hi=m
    s=run(lam0=lo,yt0=yt,n=3000)[-1][1]; b=beta(s)[0]
    print(f"{lab:8s}: λ(M_Pl)=0 には λ(m_t) = {lo:.4f} → m_h ≈ {v*np.sqrt(2*lo):.1f} GeV（そのとき β_λ(M_Pl) = {b:+.2e}）")
print(f"観測 m_h = 125.1 GeV ↔ λ(m_t) ≈ 0.126（MS-bar）。素朴な m_h = v√(2λ) の換算は MS-bar と極質量の差（数 GeV）を無視している")
