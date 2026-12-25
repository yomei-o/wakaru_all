import numpy as np
rng=np.random.default_rng(11)
d=4000; N=100
def progress(weights_fn,sstar,steps=60):
    x=np.ones(d)*1.0; R=np.linalg.norm(x); ph=[]
    for t in range(steps):
        s=sstar*R/d; E=rng.standard_normal((N,d)); X=x+s*E; f=(X**2).sum(1)
        z=(f-f.mean())/f.std(); w=weights_fn(z); x=x+s*(w@E)
        Rn=np.linalg.norm(x); ph.append(d*(R-Rn)/R); R=Rn
    return np.mean(ph[10:])
res={}
for name,fn in [('Boltzmann b=0.5',lambda z: (lambda e:e/e.sum())(np.exp(-0.5*z))),
                ('Boltzmann b=1',lambda z: (lambda e:e/e.sum())(np.exp(-1.0*z))),
                ('Boltzmann b=2',lambda z: (lambda e:e/e.sum())(np.exp(-2.0*z))),
                ('optimal linear w=-z/N',lambda z: -z/N)]:
    best=max((progress(fn,s),s) for s in np.linspace(2,160,25))
    res[name]=best; print(f"{name:24s}: best normalized progress φ* = {best[0]:6.2f} at σ* = {best[1]:.0f}",flush=True)
print(f"theory: Boltzmann b: φ*=N b^2 e^(-b^2)/2 -> b=1: {N/(2*np.e):.2f}; b=0.5: {N*0.25*np.exp(-0.25)/2:.2f}; b=2: {N*4*np.exp(-4)/2:.2f}; optimal linear: N/2 = {N/2:.1f}")
print(f"ratio Boltzmann(b=1)/optimal = {res['Boltzmann b=1'][0]/res['optimal linear w=-z/N'][0]:.3f}  (1/e = {1/np.e:.3f})")
