# 宇宙の膨張は、加速勾配法の摩擦か
# 場の方程式 φ'' + 3H φ' + V'(φ) = 0、a ∝ t^p なら H = p/t、摩擦 r/t（r = 3p）
# ネステロフの加速法の連続極限（Su–Boyd–Candès 2016）：x'' + (3/t) x' + ∇f = 0 → r = 3 ⇔ p = 1 ⇔ a ∝ t（c·t=一定）
import numpy as np
print("(1) 離散のネステロフ法の慣性係数 (k−1)/(k+2) = 1 − 3/k + … → 摩擦 3/t")
for k in [10,100,1000]: print(f"    k = {k}: (k−1)/(k+2) = {(k-1)/(k+2):.5f}、1 − 3/k = {1-3/k:.5f}")
def solve(r,gam,T=2e4,x0=1.0):
    # f = |x|^γ / γ、t0 = 1 から。RK4、刻みは t に比例して伸ばす（対数時間）
    f=lambda x: abs(x)**gam/gam; df=lambda x: np.sign(x)*abs(x)**(gam-1)
    t=1.0; x=x0; v=0.0; ts=[];fs=[]
    while t<T:
        h=min(0.01*t,0.02/(1+abs(x)**((gam-2)/2)+1e-9)) if gam>2 else 0.01*min(t,1/np.sqrt(1))
        h=min(h,0.02*t)
        def F(t,x,v): return v, -r/t*v-df(x)
        k1=F(t,x,v);k2=F(t+h/2,x+h/2*k1[0],v+h/2*k1[1]);k3=F(t+h/2,x+h/2*k2[0],v+h/2*k2[1]);k4=F(t+h,x+h*k3[0],v+h*k3[1])
        x+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); t+=h
        ts.append(t); fs.append(f(x)+0.5*v*v)
    ts=np.array(ts); E=np.array(fs)
    sel=ts>T/100; sl=np.polyfit(np.log(ts[sel]),np.log(E[sel]),1)[0]
    return sl
print("\n(2) エネルギー（損失 ＋ 運動）E = f + ½x'² の減り方 E ∝ t^s。f = |x|^γ/γ")
print("    r（摩擦 r/t）と宇宙：放射 r = 1.5（a ∝ t^½）、物質 r = 2（t^⅔）、c·t=一定 r = 3（a ∝ t）、r = 4.5（t^1.5）")
print("    理論（Attouch ら 2019）：凸関数全体での保証は r ≥ 3 で t^-2、r < 3 で t^(−2r/3)")
gams=[2,4,8,16]
print("        r  " + "".join(f"  γ = {g:<5d}" for g in gams) + "  最悪   保証 min(2, 2r/3)")
for r in [1.5,2.0,3.0,4.5]:
    s=[solve(r,g) for g in gams]
    print(f"    {r:5.1f}  " + "".join(f"  {x:+8.3f}" for x in s) + f"  {max(s):+6.3f}  {-min(2,2*r/3):+6.3f}",flush=True)
