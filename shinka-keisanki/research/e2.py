# E2: one-generation progress on sphere L=|x|^2/2 from R=1. Where is the optimal selection strength vs REM beta_c?
import numpy as np
rng=np.random.default_rng(1)
def run(d,N,sigma,betas,T=400):
    x=np.zeros(d);x[0]=1.0
    out=[]
    E=rng.standard_normal((T,N,d))
    Y=x+sigma*E; L=0.5*(Y**2).sum(-1)
    sL=L.std(axis=1).mean()
    for b in betas:
        a=-b*L; a-=a.max(1,keepdims=True); w=np.exp(a); w/=w.sum(1,keepdims=True)
        xn=(w[...,None]*Y).sum(1)
        out.append(1-np.linalg.norm(xn,axis=1).mean())
    return np.array(out),sL
for d in [10,100]:
  for N in [20,200,2000]:
    best=None
    for sigma in np.geomspace(0.02,1.0,25):
        betas=np.geomspace(0.01,1e4,80)
        prog,sL=run(d,N,sigma,betas,T=max(20,40000//N))
        i=prog.argmax()
        if best is None or prog[i]>best[0]:
            best=(prog[i],sigma,betas[i],sL)
    p,sg,b,sL=best
    bc=np.sqrt(2*np.log(N))/sL
    print(f"d={d:4d} N={N:5d}: best progress={p:.4f} at sigma={sg:.3f}, beta={b:.3g}; REM beta_c={bc:.3g}; beta/beta_c={b/bc:.2f}")
