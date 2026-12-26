import numpy as np
exec(open('h1_heilbronn.py').read().split('for n in')[0])
def es2(n,kind,K=60,iters=3000,seed=0,sig0=0.1):
    r=np.random.default_rng(seed); x=r.random((n,2)); sig=sig0; best=minarea(x)
    for it in range(iters):
        if kind=='gauss': E=r.standard_normal((K,n,2))
        elif kind=='cauchy': E=np.clip(r.standard_cauchy((K,n,2)),-20,20)
        else: E=r.standard_t(3,(K,n,2))
        Y=np.clip(x+sig*E,0,1); J=-minarea(Y)
        w=np.exp(-(J-J.min())/(J.std()+1e-300)); w/=w.sum()
        x=np.clip(x+sig*np.tensordot(w,np.clip(E,-3,3),1),0,1); sig*=0.9985
        best=max(best,minarea(x))
    return best
for n in [7,8]:
    for kind in ['gauss','t3','cauchy']:
        v=np.array([es2(n,kind,seed=s) for s in range(16)])
        print(f"n={n} {kind:6s}: best {v.max()/known[n]:.5f}  median {np.median(v)/known[n]:.4f}  hits(>0.999) {np.sum(v>0.999*known[n])}/16",flush=True)
