# たくさん集まると崩壊しなくなるか
# (1) パウリの排他：電子の海の中の中性子の β 崩壊（T = 0、理想気体、反跳と核力は無視）
# (2) 理想 npe 気体の β 平衡：どの密度で中性子が安定になるか、陽子の割合
# (3) ディッケの亜放射：N 個の放射体（スカラー近似の有効ハミルトニアン）の集団の崩壊率
# (4) 陽子崩壊への当てはめ：ゼノン時間、パウリ（終状態のエネルギー vs フェルミエネルギー）
import numpy as np
me,mp,mn=0.51099895,938.27208816,939.56542052; hbarc=197.3269804  # MeV, MeV fm
E0=mn-mp   # 電子の最大全エネルギー（反跳を無視）= 1.293 MeV
def spec(E): p=np.sqrt(np.maximum(E**2-me**2,0)); return p*E*(E0-E)**2
Eg=np.linspace(me,E0,200001); full=np.trapezoid(spec(Eg),Eg)
print("(1) 電子の海の中の中性子の崩壊率（自由な中性子 = 1、寿命 878 秒）")
print(f"{'電子のフェルミ全エネルギー μ_e (MeV)':>34} {'電子の密度 (cm⁻³)':>18} {'崩壊率の比':>12} {'寿命':>14}")
for mu in [0.6,0.8,1.0,1.1,1.2,1.25,1.28,1.293]:
    kF=np.sqrt(max(mu**2-me**2,0)); ne=(kF/hbarc)**3/(3*np.pi**2)*1e39
    g=Eg[Eg>=mu]; r=np.trapezoid(spec(g),g)/full if len(g)>1 else 0.0
    life=878/r if r>0 else np.inf
    print(f"{mu:34.3f} {ne:18.2e} {r:12.3e} {('%.3g 秒'%life) if np.isfinite(life) else '∞（安定）':>14}")
# (2) β 平衡
def npe(nB):  # fm^-3
    lo,hi=0.0,0.5
    for _ in range(80):
        x=(lo+hi)/2; nn=(1-x)*nB; np_=x*nB
        kn=(3*np.pi**2*nn)**(1/3)*hbarc; kp=(3*np.pi**2*np_)**(1/3)*hbarc
        f=np.sqrt(mn**2+kn**2)-np.sqrt(mp**2+kp**2)-np.sqrt(me**2+kp**2)
        if f>0: lo=x
        else: hi=x
    return x
print("\n(2) 理想 npe 気体の β 平衡（核力なし）：陽子の割合 x_p = n_p/n_B")
for rho in [1e7,1e8,1e10,1e12,2.8e14,1e15]:
    nB=rho/1.6726e-24/1e39
    kth=np.sqrt(E0**2-me**2)/hbarc; nth=kth**3/(3*np.pi**2)
    x=npe(nB) if nB>nth else 1.0
    print(f"  ρ = {rho:8.1e} g/cm³ : x_p = {x:.4f}" + ("（中性子なし：電子の海が浅く、中性子は崩壊する）" if x>=1 else ""))
kth=np.sqrt(E0**2-me**2)/hbarc; nth=kth**3/(3*np.pi**2); print(f"  中性子が安定になるしきい値：電子の密度 {nth*1e39:.2e} cm⁻³ ≈ 質量密度 {nth*1e39*1.6726e-24:.2e} g/cm³")
# (3) ディッケ：有効ハミルトニアン H = −i(Γ/2)M、M_ij = e^{ikr}/(ikr)（i≠j）、M_ii = 1（スカラー近似）。崩壊率 = Re 固有値（単独 = 1）
print("\n(3) ディッケ：一直線に並べた N 個の放射体の、一番速い／一番遅い集団の崩壊率（単独 = 1、相互作用込み）")
for d in [0.1,0.25]:
    print(f"  間隔 d = {d} λ")
    prev=None
    for N in [4,8,16,32,64,128]:
        x=np.arange(N)*d*2*np.pi; R=np.abs(x[:,None]-x[None,:])
        with np.errstate(divide='ignore',invalid='ignore'):
            M=np.where(R==0,1.0+0j,np.exp(1j*R)/(1j*np.where(R==0,1,R)))
        ev=np.linalg.eigvals(M).real
        s=f"    N={N:3d}: 最速 {ev.max():6.2f}  最遅 {ev.min():.2e}"
        if prev: s+=f"   最遅の N 依存の指数 {np.log(ev.min()/prev)/np.log(2):.2f}"
        print(s); prev=ev.min()
# (4) 陽子崩壊
print("\n(4) 陽子崩壊に当てはめると")
print(f"  ゼノン時間の目安 ħ/m_p = {hbarc*1e-15/2.998e8/mp:.1e} 秒（これより速く観測し続けないと崩壊は止まらない）")
print(f"  p → e⁺π⁰ の陽電子のエネルギー ≈ {(mp**2+0.511**2-134.98**2)/(2*mp):.0f} MeV、酸素の原子核の中の陽子のフェルミエネルギー ≈ 38 MeV：終状態はふさがらない")
print(f"  水の中の陽子どうしの距離 ≈ 0.3 nm、崩壊で出る粒子の波長 ≈ {2*np.pi*hbarc/459*1e-15*1e9:.1e} nm：桁違いで、ディッケの集団効果は起きない")
