# E1: ES with Boltzmann selection on locally-linear landscape == Random Energy Model?
import numpy as np
rng=np.random.default_rng(0)
s=1.0  # std of L across samples (= sigma*|grad|)
for N in [100,10_000,1_000_000]:
    bc=np.sqrt(2*np.log(N))/s
    print(f"N={N}  beta_c={bc:.3f}")
    for r in [0.25,0.5,0.75,1.0,1.5,2,3,5]:
        b=r*bc; Y2=[];par=[]
        for t in range(200 if N<1e6 else 20):
            z=rng.standard_normal(N)       # projection of eps on -grad direction; L_i = -s z
            a=b*s*z; a-=a.max(); w=np.exp(a); w/=w.sum()
            Y2.append((w**2).sum()); par.append((w*z).sum())
        th_par = b*s if r<1 else np.sqrt(2*np.log(N))       # annealed / frozen
        th_Y2 = 0 if r<1 else 1-1/r
        print(f"  b/bc={r:4.2f}  E[sum w^2]={np.mean(Y2):.3f} (REM N->inf:{th_Y2:.3f})   step/sigma={np.mean(par):.3f} (theory {th_par:.3f})")
