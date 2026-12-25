# Entanglement c-function c(l) = 3 dS/dln l for a massive free boson chain (1+1D). Decreases 1 -> 0 as layers coarse-grain past 1/m.
import numpy as np
def S_block(K, l):
    w,U=np.linalg.eigh(K); X=(U*(0.5/np.sqrt(w)))@U.T; P=(U*(0.5*np.sqrt(w)))@U.T
    nu=np.sqrt(np.clip(np.linalg.eigvals(X[:l,:l]@P[:l,:l]).real,0.25,None))
    a=nu+0.5; b=np.clip(nu-0.5,1e-300,None)
    return float(np.sum(a*np.log(a)-np.where(nu>0.5+1e-12,b*np.log(b),0)))
N=1600
ls=np.unique(np.round(np.geomspace(2,300,24)).astype(int))
for m in [1e-3,0.02,0.1]:
    K=np.diag(np.full(N,2+m*m))-np.diag(np.ones(N-1),1)-np.diag(np.ones(N-1),-1); K[0,-1]=K[-1,0]=-1
    S=np.array([S_block(K,l) for l in ls]); lnl=np.log(ls)
    c=3*np.gradient(S,lnl)
    print(f"m={m}: "+"  ".join(f"l={l}:c={ci:.2f}" for l,ci in list(zip(ls,c))[::3]),flush=True)
# free fermion (Ising-like) for comparison: massive Dirac via dimerized hopping, c: 1 -> 0
def S_ferm(Cm,l):
    e=np.linalg.eigvalsh(Cm[:l,:l]); e=np.clip(e,1e-12,1-1e-12); return float(-np.sum(e*np.log(e)+(1-e)*np.log(1-e)))
for d in [0.0,0.05]:
    h=np.zeros((N,N))
    for i in range(N): j=(i+1)%N; t=1+(d if i%2==0 else -d); h[i,j]=h[j,i]=-t
    w,U=np.linalg.eigh(h); Cm=U[:,w<0]@U[:,w<0].T
    ls2=np.unique((np.geomspace(2,300,24)/2).astype(int)*2)
    S=np.array([S_ferm(Cm,l) for l in ls2]); c=3*np.gradient(S,np.log(ls2))
    print(f"fermion dimer d={d}: "+"  ".join(f"l={l}:c={ci:.2f}" for l,ci in list(zip(ls2,c))[::3]),flush=True)
