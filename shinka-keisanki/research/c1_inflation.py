# Baseline-free ES on L = L0 + a th^2/2 (1-D).  Langevin prediction: P(th) ∝ L^-2 exp(+c/L), c = 2 N sigma^2/eta
# (same functional form as stochastic-inflation / Hartle-Hawking-type  exp(+const/V)).
# Contrast: with baseline subtraction (L - mean), noise no longer ∝ L, distribution becomes ~Gaussian, no power tail.
import numpy as np
rng=np.random.default_rng(0)
L0,a,sig,N,eta=1.0,1.0,0.1,10,0.01
L=lambda x: L0+0.5*a*x*x
def chain(baseline,R=2000,T=20000):
    th=np.zeros(R); out=[]
    for t in range(T):
        e=rng.standard_normal((R,N)); Ly=L(th[:,None]+sig*e)
        if baseline: Ly=Ly-Ly.mean(1,keepdims=True)
        g=(Ly*e).mean(1)/sig
        th=th-eta*g
        if t>5000 and t%10==0: out.append(th.copy())
    return np.concatenate(out)
c=2*N*sig**2/eta
x=chain(False)
bins=np.array([0,0.5,1,1.5,2,3,4,6,8,12,16])
h,_=np.histogram(np.abs(x),bins=bins); emp=h/h.sum()
g=np.linspace(0,60,600001); p=L(g)**-2*np.exp(c/L(g))
pred=np.array([np.trapz(p[(g>=lo)&(g<hi)],g[(g>=lo)&(g<hi)]) for lo,hi in zip(bins[:-1],bins[1:])]); pred/=np.trapz(p[g<16],g[g<16])
print(f"no baseline, c={c}:  |theta| bin   empirical   theory L^-2 e^(c/L)")
for lo,hi,e_,p_ in zip(bins[:-1],bins[1:],emp,pred): print(f"   [{lo:4},{hi:4})   {e_:.5f}    {p_:.5f}")
print("  tail: P(|th|>8)=",np.mean(np.abs(x)>8)," P(|th|>16)=",np.mean(np.abs(x)>16), " ratio (theory th^-3 tail ->8):", np.mean(np.abs(x)>8)/max(np.mean(np.abs(x)>16),1e-9))
xb=chain(True)
print("with baseline: std=",xb.std()," P(|th|>2)=",np.mean(np.abs(xb)>2), " (no baseline P(|th|>2)=",np.mean(np.abs(x)>2),")")
