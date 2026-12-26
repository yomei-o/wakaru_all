# Semi-analytic progress rate for Boltzmann-weighted ES on a quadratic with effective dimension d.
# J_k = -x z_k + x/sqrt(2d) n_k (normalized);  psi(x,b) = x E[sum w z] - x^2/2 ( E[sum w^2] + sqrt(2/d) E[sum w^2 n] )
import numpy as np
rng=np.random.default_rng(0); M=6000
def psi_best(K,d,b):
    z=rng.standard_normal((M,K)); n=rng.standard_normal((M,K))
    best=-1e9
    for x in np.geomspace(0.05,200,60):
        J=-z+x/np.sqrt(2*d)*n
        T=J.std(1,keepdims=True)/b
        w=np.exp(-(J-J.min(1,keepdims=True))/T); w/=w.sum(1,keepdims=True)
        C=(w*z).sum(1).mean(); S=(w*w).sum(1).mean(); Q=(w*w*n).sum(1).mean()
        p=x*C-x*x/2*(S+np.sqrt(2/d)*Q)
        best=max(best,p)
    return best
bs=[1,1.4,2,2.8,4,5.6,8,11,16,22,32]
print("K   d_eff   theory b*   (measured b* from d3/d4)")
meas={(16,4.84):3.75,(16,16.46):2.81,(16,92.68):1.58,(64,4.84):6.67,(64,16.46):2.81,(64,92.68):2.11,(256,4.84):8.89,(256,16.46):5.0,(256,92.68):2.11,(64,2.47):11.9,(256,2.47):28}
for (K,d),mb in meas.items():
    P=[psi_best(K,d,b) for b in bs]; i=int(np.argmax(P))
    print(f"{K:4d} {d:6.2f}    {bs[i]:5.1f}    ({mb})   psi(b=1)/psi*={P[0]/P[i]:.2f}",flush=True)
