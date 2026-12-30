# 進化がトンネルの指数を測る：二重井戸 V = (x² − a²)²/(8a²)（井戸の底の振動数 1、障壁 a²/8）
# 基底 E0：制約なしの集団。第一励起 E1：x = 0 を越えた個体を殺す固定節（鏡像補正つき、番外⑲）
# トンネル分裂 ΔE = E1 − E0 は虚時間の作用 S0 = ∫√(2V) dx = (2/3) a² について ∝ e^{−S0}
import numpy as np
rng=np.random.default_rng(21)
def V(x,a): return (x*x-a*a)**2/(8*a*a)
def exact(a):
    L=a+6; n=3000; x=np.linspace(-L,L,n); h=x[1]-x[0]
    d=1/h**2+V(x,a); o=-0.5/h**2*np.ones(n-1)
    w=np.linalg.eigvalsh(np.diag(d)+np.diag(o,1)+np.diag(o,-1)); return w[0],w[1]
def dmc(a,node,tau=0.01,N=40000,T=60.0):
    x=a*np.sign(rng.random(N)-0.5)+rng.normal(0,0.7,N)
    if node: x=np.abs(x)
    Es=[]
    for s in range(int(T/tau)):
        x0=x; x=x+np.sqrt(tau)*rng.normal(size=N)
        w=np.exp(-tau*(V(x0,a)+V(x,a))/2)
        if node:
            # x>0 側だけで考える：越えた個体、1 ステップ内に越えて戻った個体（確率 e^{−2 x0 x/τ}）を殺す
            dead=(x<=0)|(rng.random(N)<np.exp(-2*np.maximum(x0,0)*np.maximum(x,0)/tau))
            w=np.where(dead,0.0,w)
        m=w.mean()
        if s>int(T/tau)//3: Es.append(-np.log(m)/tau)
        c=np.cumsum(w); c/=c[-1]; u=(rng.random()+np.arange(N))/N; x=x[np.searchsorted(c,u)]
    Es=np.array(Es); k=len(Es)//10
    blocks=Es[:k*10].reshape(10,k).mean(1)
    return Es.mean(), blocks.std()/np.sqrt(10)
print(f"{'a':>4} {'S0':>6} {'E0 進化':>9} {'E1 固定節':>10} {'ΔE 進化':>16} {'ΔE 厳密':>10} {'ln ΔE':>8}")
rows=[]
for a in [1.5,2.0,2.5,3.0]:
    e0,s0=dmc(a,False); e1,s1=dmc(a,True); E0,E1=exact(a); S0=2*a*a/3
    rows.append((S0,e1-e0,np.hypot(s0,s1),E1-E0))
    print(f"{a:4g} {S0:6.3f} {e0:9.5f} {e1:10.5f} {e1-e0:9.5f}±{np.hypot(s0,s1):.5f} {E1-E0:10.6f} {np.log(E1-E0):8.3f}",flush=True)
S=np.array([r[0] for r in rows]); dE=np.array([r[3] for r in rows])
print("厳密な ΔE の傾き d ln ΔE / d S0 =",np.round(np.diff(np.log(dE))/np.diff(S),3),"（インスタントンなら −1 ＋ 前因子 √S0 の補正 1/(2S0)）")
print("前因子込み d ln(ΔE/√S0)/dS0 =",np.round(np.diff(np.log(dE/np.sqrt(S)))/np.diff(S),3))
