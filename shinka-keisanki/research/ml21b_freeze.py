# 学習率を η_S ∝ n^(−p) で下げたとき、量子の学習（ランジュバン）は最後まで混ざるか
# 深い二重井戸 V = 3(x²−1)²（ħ = m = 1）。全員を右の井戸から出発させ、左にいる割合を更新回数ごとに記録
import numpy as np
rng=np.random.default_rng(3)
L=6; N=800; xs=np.linspace(-L/2,L/2,N); dx=xs[1]-xs[0]
V=3*(xs**2-1)**2
H=np.diag(1/dx**2+V)+np.diag(-0.5/dx**2*np.ones(N-1),1)+np.diag(-0.5/dx**2*np.ones(N-1),-1)
E,U=np.linalg.eigh(H); sc=np.gradient(np.log(U[:,0]**2+1e-300),dx)
print(f"基底 E0 = {E[0]:.4f}、分裂 E1 − E0 = {E[1]-E[0]:.4f} → 混ざる時間の目安 1/(E1−E0) = {1/(E[1]-E[0]):.1f}")
chk=[10**k for k in range(3,6)]+[300000]
print("  p     n=1e3   n=1e4   n=1e5   n=3e5    Σ η（3e5 まで）  Σ η（∞）  予想 ½(1−e^(−ΔE·Σ))")
for p in [0.8,1.0,1.5,2.0,3.0]:
    x=np.full(2000,1.0); S=0; row=[]
    for n in range(1,300001):
        e=0.002*(1000/(n+1000))**p; S+=e
        x=x+0.5*e*np.interp(x,xs,sc)+np.sqrt(e)*rng.normal(size=x.size)
        x=np.clip(x,-L/2+0.01,L/2-0.01)
        if n in chk: row.append(np.mean(x<0))
    lim="∞" if p<=1 else f"{0.002*1000/(p-1):.2f}"
    print(f"  {p:3.1f}  "+"".join(f"  {r:6.3f}" for r in row)+f"   {S:10.2f}      {lim:>6}    {0.5*(1-np.exp(-(E[1]-E[0])*S)):.3f}",flush=True)
