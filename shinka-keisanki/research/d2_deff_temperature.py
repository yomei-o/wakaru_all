import numpy as np
n=100; K=64
def make(alpha):
    lam=np.arange(1,n+1,dtype=float)**(-alpha); return lam, lam.sum()**2/(lam**2).sum()
def run(lam,sig_rel,c,iters=25,seed=0):
    rng=np.random.default_rng(seed); x=rng.standard_normal(n)/np.sqrt(lam)  # equal energy per mode
    f=lambda X: 0.5*(X**2*lam).sum(-1); f0=f(x)
    for it in range(iters):
        sig=sig_rel*np.sqrt(2*f(x)/lam.sum())         # scale-aware noise (like sigma ∝ distance)
        E=rng.standard_normal((K,n)); J=f(x+sig*E)
        w=np.exp(-(J-J.min())/(c*J.std()+1e-300)); w/=w.sum(); x=x+sig*(w@E)
    return np.log(f0/f(x))/iters     # log-progress per iteration
cs=[0.05,0.1,0.2,0.35,0.5,0.7,1.0,1.5,2.0]; sigs=np.geomspace(0.05,8,16)
print(" alpha   d_eff   best b=1/c   best progress   (progress at b=1)")
for a in [3.0,1.5,1.0,0.75,0.5,0.25,0.0]:
    lam,PR=make(a)
    tab=np.array([[np.mean([run(lam,s,c,seed=k) for k in range(3)]) for c in cs] for s in sigs])
    i,j=np.unravel_index(np.argmax(tab),tab.shape)
    print(f"{a:5.2f}  {PR:7.2f}     {1/cs[j]:6.2f}        {tab[i,j]:.4f}        ({tab[:,cs.index(1.0)].max():.4f})",flush=True)
print(f"REM freezing b_c = sqrt(2 ln K) = {np.sqrt(2*np.log(K)):.2f}")
