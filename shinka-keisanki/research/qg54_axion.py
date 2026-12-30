# 強い CP 問題とアクシオン：θ を自分で 0 に戻す場が、暗黒物質をどれだけ残すか（ずれの機構、misalignment）
import numpy as np
MPl=1.22089e19; g=61.75; Lam=0.15; s0=2891.2; rhoc_h2=1.0537e-5   # cm⁻³, GeV cm⁻³
print("(1) 中性子の電気双極子 |d_n| < 1.8e-26 e·cm（2020）、d_n ≈ 2.4e-16 θ e·cm（目安）→ θ <", f"{1.8e-26/2.4e-16:.1e}")
def m_of_T(T,m0): return m0*min(1.0,(T/Lam)**-4.08)
def T_of_t(t): return np.sqrt(MPl/(2*t*1.66*np.sqrt(g)))
def relic(fa,th0):
    m0=5.7e-15*(1e12/fa)   # GeV（5.7 μeV × 10¹² GeV/f_a）
    # 始め：m ≪ H になる時刻
    t=1e-3/m_of_T(T_of_t(1e10),m0)*0+1.0
    t=1e10   # GeV⁻¹
    while m_of_T(T_of_t(t),m0)*t>1e-3: t/=10
    th=th0; w=0.0
    def f(t,y): th,w=y; T=T_of_t(t); m=m_of_T(T,m0); return np.array([w,-1.5/t*w-m*m*np.sin(th)])
    while True:
        T=T_of_t(t); m=m_of_T(T,m0); H=1/(2*t)
        if m/H>400: break
        dt=min(0.02/m,0.02*t)
        y=np.array([th,w]); k1=f(t,y);k2=f(t+dt/2,y+dt/2*k1);k3=f(t+dt/2,y+dt/2*k2);k4=f(t+dt,y+dt*k3); th,w=y+dt/6*(k1+2*k2+2*k3+k4); t+=dt
    rho=fa**2*(0.5*w*w+m*m*(1-np.cos(th))); n=rho/m
    s=2*np.pi**2/45*g*T**3
    Y=n/s; Oh2=m0*Y*s0/rhoc_h2
    return Oh2,T
print("\n(2) ずれの機構：宇宙のはじめ θ は 0 でない値 θ₀ で凍っていて、アクシオンが重くなる（T ~ 1 GeV）と 0 のまわりで振動し始める。その振動のエネルギーが暗黒物質")
for fa in [1e11,3e11,1e12,3e12]:
    o,Tend=relic(fa,1.0); print(f"  f_a = {fa:.0e} GeV（m_a = {5.7*1e12/fa:.2f} μeV）、θ₀ = 1：Ω_a h² = {o:.3f}")
print("  観測の暗黒物質 Ω h² = 0.120")
o1,_=relic(1e12,1.0); o2,_=relic(1e12,0.5)
print(f"  θ₀ を 1 → 0.5 にすると {o1:.3f} → {o2:.3f}（比 {o1/o2:.2f}、θ₀² なら 4）")
print("  文献の目安 Ω_a h² ≈ 0.1〜0.2 × θ₀² (f_a/10¹² GeV)^1.17（g* や QCD の温度依存の扱いで変わる）")
lo,hi=1e11,3e12
for _ in range(30):
    mid=np.sqrt(lo*hi)
    if relic(mid,1.0)[0]<0.12: lo=mid
    else: hi=mid
print(f"\n(3) θ₀ = 1 で観測の 0.120 をちょうど出す f_a = {mid:.2e} GeV、m_a = {5.7e12/mid:.1f} μeV（ADMX などが探している範囲）")
