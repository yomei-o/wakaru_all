# 進化（ガウスの突然変異＋選択 e^{-τV}）がシュレーディンガー方程式の基底状態を解く（拡散モンテカルロ）
import numpy as np
rng=np.random.default_rng(2)
def evolve(V,dim,tau,N=20000,steps=4000,x0=None):
    x=rng.normal(size=(N,dim))*0.5 if x0 is None else x0(N)
    Eref=0.0; Es=[]
    for s in range(steps):
        x=x+np.sqrt(tau)*rng.normal(size=x.shape)          # 突然変異（ES の揺らぎ σ²=τ）
        w=np.exp(-tau*(V(x)-Eref))                           # 選択（ボルツマン重み）
        n=rng.poisson(w*N/w.sum()) if False else None
        # 重みに比例して N 個を選び直す（系統的リサンプリング）
        c=np.cumsum(w); c/=c[-1]; u=(rng.random()+np.arange(N))/N
        x=x[np.searchsorted(c,u)]
        Eref=Eref-np.log(w.mean())/tau                       # 成長率 = エネルギー
        if s>steps//2: Es.append(Eref)
    return np.mean(Es),np.std(Es)/np.sqrt(len(Es)/50),x
for name,V,dim,exact in [
    ("調和振動子 V=x²/2",lambda x:0.5*(x**2).sum(1),1,0.5),
    ("非調和 V=x⁴",lambda x:(x**4).sum(1),1,0.667986259),
    ("3次元調和 V=r²/2",lambda x:0.5*(x**2).sum(1),3,1.5),
    ("水素原子 V=-1/r",lambda x:-1/np.sqrt((x**2).sum(1)),3,-0.5)]:
    res=[]
    for tau in [0.04,0.02,0.01]:
        E,err,x=evolve(V,dim,tau,steps=int(80/tau) if dim<3 else int(60/tau),N=10000)
        res.append((tau,E))
    # τ→0 外挿（一次）
    t=np.array([r[0] for r in res]);e=np.array([r[1] for r in res])
    a,b=np.polyfit(t,e,1)
    print(f"{name}: "+"  ".join(f"τ={tt}:{ee:.4f}" for tt,ee in res)+f"  外挿 {b:.4f}  厳密 {exact}")
# 集団の形 = ψ0（ψ0² ではない）：調和振動子で分散を確認
_,_,x=evolve(lambda x:0.5*(x**2).sum(1),1,0.01,N=40000,steps=4000)
print("調和振動子の集団の分散:",round(float(x.var()),4)," ψ0 なら 1.0、ψ0² なら 0.5")
