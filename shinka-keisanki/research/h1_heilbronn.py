import numpy as np, itertools
known={5:np.sqrt(3)/9,6:1/8,7:0.0838590,8:(np.sqrt(13)-1)/36}
def minarea(P):   # P (...,n,2) in [0,1]^2
    n=P.shape[-2]; T=np.array(list(itertools.combinations(range(n),3)))
    a,b,c=P[...,T[:,0],:],P[...,T[:,1],:],P[...,T[:,2],:]
    A=0.5*np.abs((b[...,0]-a[...,0])*(c[...,1]-a[...,1])-(c[...,0]-a[...,0])*(b[...,1]-a[...,1]))
    return A.min(-1)
def es(n,b,K=60,iters=3000,seed=0,sig0=0.1):
    r=np.random.default_rng(seed); x=r.random((n,2)); sig=sig0; best=(minarea(x),x.copy())
    for it in range(iters):
        E=r.standard_normal((K,n,2)); Y=np.clip(x+sig*E,0,1); J=-minarea(Y)
        w=np.exp(-b*(J-J.min())/(J.std()+1e-300)); w/=w.sum()
        x=np.clip(x+sig*np.tensordot(w,E,1),0,1); sig*=0.9985
        m=minarea(x)
        if m>best[0]: best=(m,x.copy())
    return best
for n in [5,6,7,8]:
    out=[]
    for b in [1,3,10]:
        v=max(es(n,b,seed=s)[0] for s in range(4)); out.append(v)
    print(f"n={n}: known {known[n]:.6f} | ES best  b=1 {out[0]:.6f}  b=3 {out[1]:.6f}  b=10 {out[2]:.6f}   ratio(best)={max(out)/known[n]:.5f}",flush=True)
