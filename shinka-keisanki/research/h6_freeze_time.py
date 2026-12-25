# Freeze vs converge: error to nearest local min as a function of iteration, start near the deep well.
import numpy as np
rng=np.random.default_rng(5)
A=np.array([1.0,1.0,2.5]); C=np.array([0.0,3.0,7.0]); W=np.array([0.3,0.3,1.0])
L=lambda x: -(A*W**2/((x[...,None]-C)**2+W**2)).sum(-1)
xs=np.linspace(6,8,2000001); tstar=xs[np.argmin(L(xs))]
def fisher(D):
    u=np.linspace(-4000,4000,8_000_001); p=(1+u*u)**(-D); p/=np.trapz(p,u)
    return np.trapz(p*(2*D*u/(1+u*u))**2,u), np.trapz(p*(-1+2*D*u*u/(1+u*u))**2,u)
checks=[1000,4000,16000,64000]
def run(D,N=4000,eta=0.02):
    th,z=6.0,1.0; out=[]
    if D is None:
        for t in range(1,checks[-1]+1):
            e=rng.standard_normal(N); Ly=L(th+z*e); Ly-=Ly.mean()
            th-=eta*z*(Ly*e).mean(); z*=np.exp(-eta*0.5*z*(Ly*(e*e-1)).mean())
            if t in checks: out.append((abs(th-tstar),z))
        return out
    nu=2*D-1; a,b=fisher(D)
    for t in range(1,checks[-1]+1):
        u=rng.standard_t(nu,N)/np.sqrt(nu); Ly=L(th+z*u); Ly-=Ly.mean()
        gth=(Ly*2*D*u/(1+u*u)).mean()/z; gz=(Ly*(-1+2*D*u*u/(1+u*u))).mean()/z
        th-=eta*z*z*gth/a; z*=np.exp(-eta*z*gz/b)
        if t in checks: out.append((abs(th-tstar),z))
    return out
print("error |th-th*| (and z) at iterations",checks)
for D in [1.0,1.25,1.5,1.75,2.0,3.0,None]:
    o=run(D); name="Gaussian" if D is None else f"Delta={D} n={D-0.5:.2f}"
    print(f"{name:18s}: "+"  ".join(f"{e:.1e}(z={z:.0e})" for e,z in o),flush=True)
