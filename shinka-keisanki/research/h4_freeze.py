# Natural-gradient ES with Student-t mutations p ∝ (1+u^2)^-Delta on the 3-well landscape.
# Prediction: freezes (final error stays finite) iff n = Delta - 1/2 <= 1  (nu=2Delta-1 <= 2, infinite variance);
#             converges for n > 1 like Gaussian.
import numpy as np
rng=np.random.default_rng(0)
A=np.array([1.0,1.0,2.5]); C=np.array([0.0,3.0,7.0]); W=np.array([0.3,0.3,1.0])
L=lambda x: -(A*W**2/((x[...,None]-C)**2+W**2)).sum(-1)
xs=np.linspace(6,8,2000001); tstar=xs[np.argmin(L(xs))]
def fisher(Delta):
    u=np.linspace(-4000,4000,8_000_001); p=(1+u*u)**(-Delta); p/=np.trapz(p,u)
    return np.trapz(p*(2*Delta*u/(1+u*u))**2,u), np.trapz(p*(-1+2*Delta*u*u/(1+u*u))**2,u)
def run(Delta,th=0.5,z=2.0,N=2000,eta=0.02,T=60000):
    nu=2*Delta-1; a,b=fisher(Delta)
    for t in range(T):
        u=rng.standard_t(nu,N)/np.sqrt(nu); Ly=L(th+z*u); Ly-=Ly.mean()
        gth=(Ly*2*Delta*u/(1+u*u)).mean()/z; gz=(Ly*(-1+2*Delta*u*u/(1+u*u))).mean()/z
        th-=eta*z*z*gth/a; z*=np.exp(-eta*z*gz/b)
        if z<1e-5: break
    return th,z,t
def gauss(th=0.5,s=2.0,N=2000,eta=0.02,T=60000):
    for t in range(T):
        e=rng.standard_normal(N); Ly=L(th+s*e); Ly-=Ly.mean()
        th-=eta*s*s*(Ly*e).mean()/s; s*=np.exp(-eta*0.5*s*(Ly*(e*e-1)).mean()/s)
        if s<1e-5: break
    return th,s,t
print(f"true minimum near 7: {tstar:.5f}")
for Delta in [1.0,1.25,1.5,1.75,2.0,3.0]:
    r=[run(Delta) for _ in range(3)]
    print(f"Delta={Delta:4} (nu={2*Delta-1:.1f}, n={Delta-0.5:.2f}): final |th-th*| = "+"  ".join(f"{abs(x-tstar):.1e}" for x,_,_ in r)+f"   final z ~ {r[0][1]:.1e} steps {r[0][2]}")
r=[gauss() for _ in range(3)]
print("Gaussian            : final |th-th*| = "+"  ".join(f"{abs(x-tstar):.1e}" for x,_,_ in r)+f"   final s ~ {r[0][1]:.1e}")
