import numpy as np
n=100
def make(alpha):
    lam=np.arange(1,n+1,dtype=float)**(-alpha); return lam, lam.sum()**2/(lam**2).sum()
def run(lam,K,sig_rel,c,iters=25,seed=0):
    rng=np.random.default_rng(seed); x=rng.standard_normal(n)/np.sqrt(lam)
    f=lambda X: 0.5*(X**2*lam).sum(-1); f0=f(x)
    for it in range(iters):
        sig=sig_rel*np.sqrt(2*f(x)/lam.sum()); E=rng.standard_normal((K,n)); J=f(x+sig*E)
        w=np.exp(-(J-J.min())/(c*J.std()+1e-300)); w/=w.sum(); x=x+sig*(w@E)
    return np.log(f0/f(x))/iters
cs=np.geomspace(0.02,1.5,16); sigs=np.geomspace(0.05,8,12)
rows=[]
for K in [16,64,256]:
    for a in [2.0,1.5,1.0,0.6,0.25]:
        lam,PR=make(a)
        tab=np.array([[np.mean([run(lam,K,s,c,seed=k) for k in range(4)]) for c in cs] for s in sigs])
        best_c=cs[np.argmax(tab.max(0))]; b=1/best_c
        rows.append((K,PR,b)); print(f"K={K:4d} d_eff={PR:6.2f} K/d={K/PR:6.2f}: b*={b:6.2f}  b*^2={b*b:7.1f}  2K/d={2*K/PR:7.1f}",flush=True)
R=np.array(rows); x=np.log(R[:,0]/R[:,1]); y=np.log(R[:,2]**2)
m=R[:,0]/R[:,1]>2; p=np.polyfit(x[m],y[m],1)
print(f"fit (K/d>2): b*^2 = {np.exp(p[1]):.2f} (K/d_eff)^{p[0]:.2f}")
