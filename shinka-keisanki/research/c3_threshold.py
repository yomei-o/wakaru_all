# Baseline-free ES gradient estimate on L = L0 + s*theta (1-D), sigma=1.
# Claim: sign of estimated gradient is right with prob Phi(sqrt(N) * s / sqrt(L0^2 + s^2)) -> learnable iff N >~ (L0/s)^2.
import numpy as np
from math import erf,sqrt
rng=np.random.default_rng(0)
Phi=lambda x:0.5*(1+erf(x/sqrt(2)))
print(" L0/s     N/(L0/s)^2   P(correct sign) empirical   theory")
for ratio in [10,100,1000]:
    for k in [0.01,0.1,1,4]:
        N=int(k*ratio**2); N=max(N,2); R=400; ok=0
        for r in range(R):
            tot=0.0; left=N
            while left>0:
                n=min(left,2_000_000); e=rng.standard_normal(n)
                tot+=((ratio+1.0*e)*e).sum(); left-=n   # L(theta+eps)=L0+s*eps with s=1, L0=ratio
            ok+= tot>0
        print(f"{ratio:6d}   {k:8.2f}      {ok/R:6.3f}             {Phi(sqrt(N)/sqrt(ratio**2+2)):6.3f}")
