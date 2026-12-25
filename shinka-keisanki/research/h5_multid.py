# d-dim natural-gradient ES with multivariate Student-t (nu) mutation, isotropic scale z.
# Conformal family: nu = d (Delta = d, massless bulk field). Prediction: freeze iff n=nu/2<1 -> only d=1 freezes, d=2 marginal, d>=3 converges.
import numpy as np, sys
rng=np.random.default_rng(0)
def make(d):
    C=np.zeros((3,d)); C[1,0]=3.0; C[2,0]=7.0; A=np.array([1.0,1.0,2.5]); W=np.array([0.3,0.3,1.0])
    def L(x):  # Lorentzian-type wells, x shape (...,d)
        r2=((x[...,None,:]-C)**2).sum(-1); return -(A*W**2/(r2+W**2)).sum(-1)
    return L,C
def fisher(d,nu,M=4_000_000):
    g=rng.standard_normal((M,d)); ch=rng.chisquare(nu,M); u=g/np.sqrt(ch/nu)[:,None]/np.sqrt(nu)  # density ∝ (1+|u|^2)^-(nu+d)/2
    r2=(u*u).sum(1); Dl=(nu+d)/2
    sth=2*Dl*u[:,0]/(1+r2); sz=-d+2*Dl*r2/(1+r2)
    return (sth**2).mean(),(sz**2).mean()
def run(d,nu,N=3000,eta=0.02,T=40000,gauss=False):
    L,C=make(d); th=np.zeros(d); th[0]=0.5; th[1%d]+=0.0; z=2.0
    if not gauss: a,b=fisher(d,nu); Dl=(nu+d)/2
    for t in range(T):
        if gauss:
            e=rng.standard_normal((N,d)); Ly=L(th+z*e); Ly-=Ly.mean()
            gth=(Ly[:,None]*e).mean(0)/z; gz=(Ly*((e*e).sum(1)-d)).mean()/z
            th=th-eta*z*z*gth; z*=np.exp(-eta*z*gz/(2*d))
        else:
            g=rng.standard_normal((N,d)); ch=rng.chisquare(nu,N); u=g/np.sqrt(ch/nu)[:,None]/np.sqrt(nu)
            r2=(u*u).sum(1); Ly=L(th+z*u); Ly-=Ly.mean()
            gth=(Ly[:,None]*2*Dl*u/(1+r2)[:,None]).mean(0)/z; gz=(Ly*(-d+2*Dl*r2/(1+r2))).mean()/z
            th=th-eta*z*z*gth/a; z*=np.exp(-eta*z*gz/b)
        if z<1e-5: break
    target=C[np.argmin(((C-th)**2).sum(1))]
    # true local min is shifted slightly from well center by other wells; refine by gradient descent on L
    x=target.copy()
    for _ in range(20000):
        h=1e-5; gr=np.array([(L(x+h*np.eye(d)[i])-L(x-h*np.eye(d)[i]))/(2*h) for i in range(d)]); x-=0.05*gr
    return np.linalg.norm(th-x), z, x[0]
for d in [1,2,3]:
    for nu in sorted(set([1,2,3,d])):
        errs=[run(d,nu) for _ in range(2)]
        tag="  <- conformal (nu=d)" if nu==d else ""
        print(f"d={d} nu={nu} (n={nu/2}): final error "+"  ".join(f"{e:.1e}" for e,_,_ in errs)+f"  z_end={errs[0][1]:.0e} well x={errs[0][2]:.2f}{tag}",flush=True)
    errs=[run(d,0,gauss=True) for _ in range(2)]
    print(f"d={d} Gaussian       : final error "+"  ".join(f"{e:.1e}" for e,_,_ in errs),flush=True)
