# 2 粒子・1 次元調和振動子：ボース（符号なし）、フェルミ（節で死ぬ）、符号つき重み（符号問題）
import numpy as np
rng=np.random.default_rng(3)
V=lambda x:0.5*(x**2).sum(1)
def run(mode,tau=0.01,N=20000,steps=6000):
    x=rng.normal(size=(N,2)); x[:,1]+=0.5
    if mode!="boson": x=np.sort(x,1)  # x1<x2 の領域から出発
    sgn=np.ones(N); Eref=0; Es=[]; avs=[]
    for s in range(steps):
        r0=x[:,1]-x[:,0]
        x=x+np.sqrt(tau)*rng.normal(size=x.shape)
        w=np.exp(-tau*(V(x)-Eref))
        if mode=="fixednode":
            r1=x[:,1]-x[:,0]
            # 節 x1=x2 を越えたら死ぬ。1 ステップの間に越えて戻る確率も引く（相対座標の分散 2τ の鏡像公式）
            w=w*(r1>0)*(1-np.exp(-np.clip(r0*r1,0,None)/tau))
        if mode=="signed":
            # 反対称化：越えたら座標を入れ替えて符号を反転（ボースの集団に符号を乗せる）
            cross=x[:,0]>x[:,1]; sgn=np.where(cross,-sgn,sgn); x[cross]=x[cross][:,::-1]
        c=np.cumsum(w); c/=c[-1]; idx=np.searchsorted(c,(rng.random()+np.arange(N))/N)
        x=x[idx]; sgn=sgn[idx]
        Eref-=np.log(w.mean())/tau
        if mode=="signed" and s%500==0: avs.append((round(s*tau,1),round(float(sgn.mean()),4)))
        if s>steps//2: Es.append(Eref)
    return np.mean(Es),avs
print("ボース（符号を無視）:",round(run("boson")[0],4)," 厳密 1.0")
for tau in [0.02,0.01,0.005]: print(f"フェルミ（固定節, τ={tau}）:",round(run("fixednode",tau=tau,steps=int(60/tau))[0],4)," 厳密 2.0")
E,avs=run("signed")
print("符号つき：平均符号 ⟨s⟩ の時間変化（理論 ∝ e^{-(E_F-E_B)t} = e^{-t}）")
for t,a in avs: print(f"   t={t}: ⟨s⟩={a}   e^-t={np.exp(-t):.4f}")
