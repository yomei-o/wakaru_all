# ES with "Zeno-window" mutations: p(u) ∝ sinc^2(u) (tail 1/u^2 like Cauchy) and sinc^4 (tail 1/u^4 like t with Delta=2).
# Prediction from ep.4: freezing depends only on the tail exponent.
import numpy as np
rng=np.random.default_rng(7)
A=np.array([1.0,1.0,2.5]); C=np.array([0.0,3.0,7.0]); W=np.array([0.3,0.3,1.0])
L=lambda x: -(A*W**2/((x[...,None]-C)**2+W**2)).sum(-1)
xs=np.linspace(6,8,2000001); tstar=xs[np.argmin(L(xs))]
def sinc(u): return np.sinc(u/np.pi)
def sample(kind,N):
    out=np.empty(0)
    while out.size<N:
        if kind=='sinc2':
            u=np.tan(np.pi*(rng.random(2*N)-0.5)); acc=sinc(u)**2*(1+u*u)/2
        elif kind=='sinc4':
            v=rng.standard_t(3,2*N)/np.sqrt(3); u=v; acc=sinc(u)**4*(1+u*u)**2/4
        elif kind=='cauchy':
            u=np.tan(np.pi*(rng.random(2*N)-0.5)); acc=np.ones_like(u)
        elif kind=='t2':
            u=rng.standard_t(3,2*N)/np.sqrt(3); acc=np.ones_like(u)
        out=np.concatenate([out,u[rng.random(u.size)<acc]])
    return out[:N]
def logp_d(kind,u):   # d/du log p
    if kind=='sinc2': return 2*(np.cos(u)/np.sin(u)-1/u)
    if kind=='sinc4': return 4*(np.cos(u)/np.sin(u)-1/u)
    if kind=='cauchy': return -2*u/(1+u*u)
    if kind=='t2': return -4*u/(1+u*u)
def fisher(kind):
    u=sample(kind,4_000_000); s=logp_d(kind,u)
    a=np.mean(s*s); b=np.mean((1+u*s)**2)
    return a,b
checks=[1000,4000,16000,32000]
def run(kind,N=4000,eta=0.02):
    a,b=fisher(kind); th,z=6.0,1.0; out=[]
    for t in range(1,checks[-1]+1):
        u=sample(kind,N); Ly=L(th+z*u); Ly-=Ly.mean(); s=logp_d(kind,u)
        s=np.clip(s,-50,50)
        gth=(Ly*(-s)).mean()/z; gz=(Ly*(-1-u*s)).mean()/z
        th-=eta*z*z*gth/a; z*=np.exp(-eta*z*gz/b)
        if t in checks: out.append((abs(th-tstar),z))
    return a,b,out
for kind in ['cauchy','sinc2','t2','sinc4']:
    a,b,o=run(kind)
    print(f"{kind:7s} (Fisher a={a:.3f}, b={b:.3f}): "+"  ".join(f"{e:.1e}(z={z:.0e})" for e,z in o),flush=True)
