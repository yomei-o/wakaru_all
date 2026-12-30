# 空間は、なぜ 3 次元か：計算機の三つの条件を n 次元の空間で調べる
# (a) 重力の波が伝わる（偏光 ≥ 1）  (b) 惑星の軌道が安定  (c) 原子が有限の大きさで安定
import numpy as np
print("(a) 重力波の偏光の数 d(d−3)/2、d = n + 1")
for n in [1,2,3,4,5]: d=n+1; print(f"  空間 {n} 次元：{max(d*(d-3)//2,0)}")
print("\n(b) 力 ∝ 1/r^(n−1)（ガウスの法則）。円軌道を 1% 押して、200 周回したときの r の最小・最大")
def orbit(n,kick=0.01,turns=200):
    F=lambda r: -1/r**(n-1)
    r=1.0; vt=np.sqrt(1/1.0**(n-2)) ; L=r*vt*(1+kick); vr=0.0
    T=2*np.pi; dt=T/2000; rmin=rmax=r
    for i in range(int(turns*2000)):
        def f(s): r,vr=s; return np.array([vr, F(r)+L*L/r**3])
        s=np.array([r,vr]); k1=f(s);k2=f(s+dt/2*k1);k3=f(s+dt/2*k2);k4=f(s+dt*k3); r,vr=s+dt/6*(k1+2*k2+2*k3+k4)
        rmin=min(rmin,r); rmax=max(rmax,r)
        if r<0.05 or r>50: return rmin,rmax,i*dt/T
    return rmin,rmax,turns
for n in [2,3,4,5]:
    a,b,t=orbit(n); print(f"  空間 {n} 次元：r の範囲 {a:.4f} 〜 {b:.4f}" + ("（安定）" if t>=200 else f"（{t:.1f} 周で中心へ落ちるか飛び去る）"))
print("\n(c) 原子：電子のシュレーディンガー方程式（ħ = m = 1）、V = −1/r^(n−2)（n = 2 は対数）。")
print("    中心の近くで電位を半径 a で打ち切り、a を小さくしたときの一番低いエネルギー（収束すれば原子は有限、発散すれば中心へ落ちる）")
def ground(n,a,R=60.0,N=6000):
    r=np.linspace(R/N,R,N); h=r[1]-r[0]
    # u = r^((n−1)/2) ψ で、−½u'' + [V + (n−1)(n−3)/(8r²)] u = E u
    if n==2: V=np.log(np.maximum(r,a))
    else: V=-1/np.maximum(r,a)**(n-2)
    Veff=V+(n-1)*(n-3)/(8*r**2)
    main=1/h**2+Veff; off=-0.5/h**2*np.ones(N-1)
    H=np.diag(main)+np.diag(off,1)+np.diag(off,-1)
    return np.linalg.eigvalsh(H)[0]
for n in [3,4,5]:
    vals=[ground(n,a) for a in [0.1,0.05,0.02,0.01]]
    print(f"  空間 {n} 次元：a = 0.1, 0.05, 0.02, 0.01 で E₀ = " + ", ".join(f"{v:.3f}" for v in vals))
print("  （3 次元は −0.5 に収束＝水素原子。4 次元以上は a とともに −∞ へ：電子は中心へ落ち、原子の大きさが決まらない）")
