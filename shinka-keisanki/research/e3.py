import numpy as np
rng=np.random.default_rng(2)
def stats(d,N,sigma,r_list,T):
    x=np.zeros(d);x[0]=1.0
    E=rng.standard_normal((T,N,d)); Y=x+sigma*E; L=0.5*(Y**2).sum(-1)
    sL=L.std(axis=1).mean(); bc=np.sqrt(2*np.log(N))/sL
    res=[]
    for r in r_list:
        a=-r*bc*L; a-=a.max(1,keepdims=True); w=np.exp(a); w/=w.sum(1,keepdims=True)
        xn=(w[...,None]*Y).sum(1)
        res.append((1-np.linalg.norm(xn,axis=1).mean(), (1/(w**2).sum(1)).mean()/N))
    return res
r_list=[0.1,0.25,0.5,0.75,1,1.5,2,4,10]
for d in [10,100]:
  for N in [20,200,2000]:
    T=max(20,40000//N)
    best=max((max(p for p,_ in stats(d,N,s,r_list,T)),s) for s in np.geomspace(0.02,1,20))
    res=stats(d,N,best[1],r_list,T*2)
    pm=max(p for p,_ in res)
    print(f"d={d} N={N} sigma={best[1]:.3f} | progress/max: "+" ".join(f"{r}:{p/pm:.2f}" for r,(p,_) in zip(r_list,res)))
    print(f"      N_eff/N: "+" ".join(f"{r}:{n:.2f}" for r,(_,n) in zip(r_list,res)))
