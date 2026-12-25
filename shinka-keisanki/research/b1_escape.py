# Escape from local minima on L(x)=x^2/2 + A(1-cos 2pi x), A=2 (1-D), start at x0=4 (a local min).
# Predictions:  annealed (weak selection): escape iff Gaussian-smoothed L_sigma loses ripple minima: sigma > sigma_c ~ 0.47, N-independent
#               frozen (strong selection): effective reach rho = sigma*sqrt(2 ln N) must exceed ~half period => sigma ~ 0.5/sqrt(2lnN)
import numpy as np, sys
rng=np.random.default_rng(0)
A=2.0
L=lambda x: 0.5*x*x + A*(1-np.cos(2*np.pi*x))
def run(sigma,N,r_mode,T=300,R=40):
    x=np.full(R,4.0)
    for t in range(T):
        y=x[:,None]+sigma*rng.standard_normal((R,N))
        Ly=L(y); s=Ly.std(1,keepdims=True)+1e-12
        r = {'weak':0.3,'opt':1.0,'strong':3*np.sqrt(2*np.log(N))}[r_mode]
        a=-(r/s)*Ly; a-=a.max(1,keepdims=True); w=np.exp(a); w/=w.sum(1,keepdims=True)
        x=(w*y).sum(1)
    return np.mean(np.abs(x)<0.5)
sig=[0.05,0.08,0.12,0.18,0.25,0.35,0.45,0.55,0.7]
for mode in ['weak','opt','strong']:
    print("mode",mode,"  sigma:",sig)
    for N in [4,16,64,256,1024,4096]:
        print(f"  N={N:5d} ", " ".join(f"{run(s,N,mode):4.2f}" for s in sig), flush=True)
