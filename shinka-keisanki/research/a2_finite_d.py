# Finite-d reduced model: L_i ∝ -(z_i - kappa*eta_i), kappa = s*/sqrt(2d), s*=sigma*d/R
# phi*(s*,b) = s* E[sum w z] - s*^2 E[sum w^2]/2   (w ∝ exp(b(z - kappa eta)))
import numpy as np
rng=np.random.default_rng(0)
def best(d,N,T=4000):
    z=rng.standard_normal((T,N)); eta=rng.standard_normal((T,N))
    out=None
    for s in np.geomspace(0.3,60,60):
        kap=s/np.sqrt(2*d); f=z-kap*eta
        for b in np.geomspace(0.05,20,60):
            a=b*f; a-=a.max(1,keepdims=True); w=np.exp(a); w/=w.sum(1,keepdims=True)
            phi=s*(w*z).sum(1).mean()-s*s*(w*w).sum(1).mean()/2
            if out is None or phi>out[0]: out=(phi,s,b,kap)
    phi,s,b,kap=out
    # REM beta_c in the same units: std of f = sqrt(1+kap^2)
    bc=np.sqrt(2*np.log(N))/np.sqrt(1+kap**2)
    return phi,s,b,kap,b/bc
print("  d     N    phi*_max/N  s*_opt  kappa   b_opt  b/b_c")
for d in [10,100,1000,10**5]:
    for N in [20,200,2000]:
        p,s,b,k,r=best(d,N,T=max(200,400000//N))
        print(f"{d:6d} {N:5d}  {p/N:8.4f}  {s:6.2f}  {k:5.2f}  {b:5.2f}  {r:5.2f}")
