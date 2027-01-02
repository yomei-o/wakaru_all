# 質量の「根」：88 の学習率は歩幅（長さ）で、SGD の学習率（長さ²）の平方根
# (1) 本物のミニバッチ回帰を RMSprop で回し、分散と 1 回あたりの戻りの速さから ħ と m を読み取る
#     予想：ħ = σ²/B（k にも η にもよらない）、m = ħ/η²（k によらない）、拡散 D = ħ/2m = η²/2
# (2) SGD 型（スコアのランジュバン、101）では m = ħ/(2η_S)。両者は η_S = η_R²/2 でつながる
# (3) 学習率を η_S ∝ n^(−p) で下げたとき、量子の学習（ランジュバン）が止まらずに混ざるのは p ≤ 1 だけ
import numpy as np, sys
rng=np.random.default_rng(7)
sig,B=1.0,8
print("(1) RMSprop（β2 = 0.999）、本物のミニバッチ回帰 y = x w* + ε、x ~ N(0,k)")
print("   k      η     分散     戻り λ   ħ=2kVar/λ  m=k/λ²   予想 m=σ²/(Bη²)")
W=200; T=200000
for eta in [0.01,0.02,0.04]:
    for k in [0.25,1.0,4.0]:
        w=np.zeros(W); v=np.full(W,k*sig**2/B); ws=[]
        for n in range(T):
            x=rng.normal(0,np.sqrt(k),(B,W)); e=rng.normal(0,sig,(B,W))
            g=(x*(x*w-e)).mean(0)
            v=0.999*v+0.001*g*g; w-=eta*g/np.sqrt(v)
            if n>20000 and n%5==0: ws.append(w.copy())
        a=np.array(ws); var=a.var()
        # 1 回あたりの戻り：5 回おきの相関から
        r=(a[1:]*a[:-1]).mean()/(a*a).mean(); lam=1-r**(1/5)
        hb=2*k*var/lam; m=k/lam**2
        print(f"  {k:5.2f} {eta:6.3f} {var:.3e} {lam:.4f}   {hb:.4f}    {m:8.1f}  {sig**2/(B*eta**2):8.1f}",flush=True)
print(f"   予想 ħ = σ²/B = {sig**2/B:.4f}")

print("\n(2) SGD 型（スコアのランジュバン x += η_S s(x) + √(2η_S) ξ、目標の分散 0.5）")
print("   η_S    分散    戻り λ   m = ħ/(2η_S)（ħ を 1 として）  ω=λ から m ω Var·2 = ħ ?")
for eS in [0.005,0.01,0.02]:
    x=rng.normal(0,1,20000); V0=0.5; xs=[]
    for n in range(4000):
        x=x+eS*(-x/V0)+np.sqrt(2*eS)*rng.normal(size=x.size)
        if n>1500: xs.append(x.copy())
    a=np.array(xs); var=a.var(); lam=1-(a[1:]*a[:-1]).mean()/(a*a).mean()
    m=1/(2*eS)
    print(f"  {eS:.3f}  {var:.4f}  {lam:.5f}   {m:7.1f}                    {2*m*lam*var:.4f}")

print("\n(3) 学習率を下げる：η_S(n) = 0.05·(100/(n+100))^p。二重井戸 V = (x²−1)² の量子基底状態（ħ = m = 1 相当のスコア）")
print("   井戸の間を行き来できるか（右の井戸から出発した粒子の、最後の左右の割合）")
# 基底状態のスコアを 101 と同じく数値で用意（格子の虚時間で |ψ|² を作る）
L=6; N=600; xs_=np.linspace(-L/2,L/2,N); dx=xs_[1]-xs_[0]
V=(xs_**2-1)**2
H=np.diag(1/dx**2+V)+np.diag(-0.5/dx**2*np.ones(N-1),1)+np.diag(-0.5/dx**2*np.ones(N-1),-1)
E,U=np.linalg.eigh(H); p0=U[:,0]**2; lp=np.log(p0+1e-300); sc=np.gradient(lp,dx)
def score(x): return np.interp(x,xs_,sc)
for pexp in [0.5,0.8,1.0,1.2,1.5,2.0]:
    x=np.full(4000,1.0); Ssum=0
    for n in range(200000):
        e=0.05*(100/(n+100))**pexp; Ssum+=e
        x=x+0.5*e*score(x)+np.sqrt(e)*rng.normal(size=x.size)   # D = ħ/2m = 1/2：x += D η s + √(2Dη) ξ
        x=np.clip(x,-L/2+0.01,L/2-0.01)
    print(f"  p = {pexp:3.1f}: Σ η = {Ssum:8.2f}、左の井戸にいる割合 {np.mean(x<0):.3f}（混ざれば 0.5）",flush=True)
