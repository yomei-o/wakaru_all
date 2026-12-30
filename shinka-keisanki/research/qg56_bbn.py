# 最初の 3 分：中性子と陽子の比の凍結から、ヘリウムの質量の割合 Y を計算する
import numpy as np
Q=1.293; tau=878.4; me=0.511; BD=2.224
def lam_np(T):   # n → p の反応率（s⁻¹）。弱い相互作用の位相空間を数値積分（電子の質量込み、ν と e の分布はフェルミ分布）
    # n + ν → p + e、n + e⁺ → p + ν̄、n → p + e + ν̄ をまとめた標準形（Weinberg の教科書の式）
    q=np.linspace(-40,40,8001)  # q = ν のエネルギー（負は反対の向きの過程）、MeV
    E=Q+q   # 電子のエネルギー（符号つき）
    ok=np.abs(E)>me
    f=np.zeros_like(q)
    Ee=np.abs(E[ok]); qq=q[ok]
    f[ok]=Ee*np.sqrt(Ee**2-me**2)*qq**2/((1+np.exp(-E[ok]/T))*(1+np.exp(qq/T)))
    return np.trapezoid(f,q)
# 規格化：T → 0 で自由崩壊 1/τ になるように
norm=None
def lam_free():
    E=np.linspace(me,Q,4001); return np.trapezoid(E*np.sqrt(E**2-me**2)*(Q-E)**2,E)
A=1/(tau*lam_free())
def rates(T): ln=A*lam_np(T); return ln, ln*np.exp(-Q/T)
xgrid=np.linspace(1e-4,40,3000)
def e_thermo(T):   # e± の ρ と s（自由度 4）。運動量は温度に合わせた格子 p = xT
    p=xgrid*T; E=np.sqrt(p**2+me**2); f=1/(np.exp(np.minimum(E/T,700))+1)
    rho=4/(2*np.pi**2)*np.trapezoid(p**2*E*f,p)
    P=4/(2*np.pi**2)*np.trapezoid(p**4/(3*E)*f,p)
    return rho,(rho+P)/T
def s_tot(T): return 4*np.pi**2/45*T**3+e_thermo(T)[1]
def Tnuc_of(eta):   # 重水素の数が中性子の数に追いつく温度：6.5 η (T/m_N)^(3/2) e^(B/T) = 1
    lo,hi=0.03,0.3
    for _ in range(60):
        m=(lo+hi)/2
        if 6.5*eta*(m/939)**1.5*np.exp(BD/m)>1: lo=m
        else: hi=m
    return (lo+hi)/2
def run(Nnu=3,eta=6.1e-10,Tov=None):
    T=10.0; a=1/T; K=a**3*s_tot(T); Tnu0=1.0   # T_ν = Tnu0/a
    Xn=1/(1+np.exp(Q/T)); t=0.0; Tn=Tov if Tov else Tnuc_of(eta); Ts=[];Xs=[]
    while T>Tn:
        rho_e,_=e_thermo(T); Tnu=Tnu0/a
        rho=np.pi**2/15*T**4+rho_e+Nnu*7/8*np.pi**2/15*Tnu**4
        H=np.sqrt(8*np.pi*rho/3)/1.22e22*1.519e21
        ln,lp=rates(T)
        da=a*0.003; dt=da/(a*H)
        Xn=(Xn+dt*lp)/(1+dt*(lp+ln)); t+=dt; a+=da   # 陰的（高温で反応が速く、陽的だと振動して不安定）
        # エントロピーの保存で T を更新
        lo,hi=T*0.9,T
        for _ in range(30):
            m=(lo+hi)/2
            if a**3*s_tot(m)>K: hi=m
            else: lo=m
        T=(lo+hi)/2; Ts.append(T); Xs.append(Xn)
    return 2*Xn,Tn,t,np.array(Ts),np.array(Xs),Tnu0/a/T
Y,Tn,t,Ts,Xs,rnu=run()
print(f"(1) 自由中性子の寿命 878.4 s で規格化した反応率。T = 1, 0.7, 0.5 MeV で λ_np = {rates(1)[0]:.3f}, {rates(0.7)[0]:.3f}, {rates(0.5)[0]:.3f} s⁻¹")
print(f"(2) 標準（N_ν = 3、η = 6.1e-10）：重水素の詰まりが外れる T ≈ {Tn*1e3:.0f} keV（時刻 約 {t:.0f} 秒）、そのときの中性子の割合 X_n = {Y/2:.4f}")
i=np.argmin(np.abs(Ts-0.8)); print(f"    凍結の目安（T = 0.8 MeV）で X_n = {Xs[i]:.3f}、平衡なら {1/(1+np.exp(Q/0.8)):.3f}")
print(f"    ヘリウムの質量の割合 Y = 2 X_n = {Y:.3f}（観測 0.245 ± 0.003）。そのとき T_ν/T = {rnu:.3f}（(4/11)^(1/3) = {(4/11)**(1/3):.3f}）")
print("(3) ニュートリノの種類を変える（膨張が速くなり、早く凍結する）")
for N in [2,3,4,5]: print(f"    N_ν = {N}: Y = {run(N)[0]:.4f}")
print("(4) η を変える")
for e in [3e-10,6.1e-10,1.2e-9]: print(f"    η = {e:.1e}: Y = {run(3,e)[0]:.4f}")
print("(5) 原子核ができ始める温度への敏感さ（本当は反応のネットワークが要る。ここは目安の切り替え）")
for Tv in [0.060,0.066,0.070,0.078,0.086]:
    r=run(3,6.1e-10,Tv); print(f"    T_nuc = {Tv*1e3:.0f} keV（{r[2]:.0f} 秒）: Y = {r[0]:.4f}")
i=np.argmin(np.abs(Ts-0.3)); print(f"(6) 中性子の割合 X_n：T = 0.3 MeV（弱い反応が止まった後、崩壊の前）で {Xs[i]:.4f}")
