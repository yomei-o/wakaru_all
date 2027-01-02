# 宇宙の膨張はネステロフ法の摩擦か（その 2）
import numpy as np
print("(1) 臨界の証拠：Su–Boyd–Candès のリャプノフ関数 ℰ = 2t²(f−f*)/(r−1) + (r−1)|x + t x'/(r−1) − x*|²")
print("    dℰ/dt = (4t/(r−1))(f−f*) − 2t f'(x)(x−x*) ≤ 2t(3−r)/(r−1)·(f−f*)。r ≥ 3 なら凸関数すべてで単調に減る")
f=lambda x: np.log(np.cosh(x)); df=lambda x: np.tanh(x)      # 凸、強凸でない（遠くで線形）
def run(r,T=400.0,x0=8.0):
    t=1.0;x=x0;v=0.0;h=1e-3;Es=[];ts=[]
    while t<T:
        def F(t,x,v): return v,-r/t*v-df(x)
        k1=F(t,x,v);k2=F(t+h/2,x+h/2*k1[0],v+h/2*k1[1]);k3=F(t+h/2,x+h/2*k2[0],v+h/2*k2[1]);k4=F(t+h,x+h*k3[0],v+h*k3[1])
        x+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);v+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]);t+=h
        if int(t/h)%200==0:
            E=2*t*t*f(x)/(r-1)+(r-1)*(x+t*v/(r-1))**2; Es.append(E); ts.append(t)
        h=min(1e-3*t,0.05)
    Es=np.array(Es); inc=np.sum(np.diff(Es)>1e-9*Es[:-1])
    return inc,len(Es)-1,f(x)*t*t
for r,lab in [(1.5,"放射"),(2.0,"物質"),(3.0,"c·t=一定"),(4.5,"a ∝ t^1.5")]:
    inc,n,ft2=run(r)
    print(f"    r = {r:3.1f}（{lab:9s}）: ℰ が増えた区間 {inc:4d}/{n}、終わりの t²·(f − f*) = {ft2:.3g}")
print("\n(2) 実際の宇宙（平坦 ΛCDM、Ωm = 0.315）の有効摩擦 r(t) = 3 t H(t)")
Om=0.315; OL=1-Om
def tH(a):
    t=2/(3*np.sqrt(OL))*np.arcsinh(np.sqrt(OL/Om)*a**1.5)   # H0 t
    H=np.sqrt(Om*a**-3+OL)                                   # H/H0
    return t*H, t
for a in [1e-3,0.1,0.3,0.5,0.75,1.0,1.5,2,3]:
    x,t=tH(a); print(f"    a = {a:6.3f}（z = {1/a-1:7.2f}）: 年齢 {t/ (67.4/977.8):6.2f} 億年×10、r = 3tH = {3*x:.3f}")
lo,hi=0.5,3.0
for _ in range(60):
    m=(lo+hi)/2
    if tH(m)[0]<1: lo=m
    else: hi=m
x,t=tH(lo); age=t/(67.4/977.8)
print(f"    r = 3（ネステロフの臨界、tH = 1）を通過するのは a = {lo:.4f}（z = {1/lo-1:+.4f}）、宇宙の年齢 {age:.2f} Gyr（今日 {tH(1)[1]/(67.4/977.8):.2f} Gyr）")
print(f"    今日の r = 3 t0 H0 = {3*tH(1)[0]:.4f}（t0 H0 = {tH(1)[0]:.4f}）")
print("\n(3) インフレーション（スローロール 3Hφ' = −V'）は、学習率 1/(3H) の普通の勾配降下。e-fold の数 = ∫V/V' dφ（換算プランク単位）＝ 勾配降下の『時間』")
print("    宇宙定数の時代（H → 一定）は、摩擦一定の重球法（ポリャク）。臨界減衰の振動数 ω = 3H/2")
