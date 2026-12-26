import numpy as np
exec(open('m3_mppi.py',encoding='utf-8').read().split('J0=cost')[0])
cs=[0.02,0.035,0.05,0.07,0.1,0.14,0.2,0.35]
K=64; dEff=2.23
print(f"(A) MPPI LQ: K/d_eff = {K/dEff:.1f} -> rule predicts b* = {np.sqrt(2*(K/dEff)**1.16):.1f}")
for s in [0.6,1.0]:
    v=[np.median([run(s,c,seed=k) for k in range(6)]) for c in cs]
    print(f"   sigma={s}: "+"  ".join(f"b={1/c:.0f}:{x:.0f}" for c,x in zip(cs,v)),flush=True)
# (B) logistic regression on synthetic correlated data, ES with Boltzmann weights
rng=np.random.default_rng(1); n,N=60,2000
Lc=rng.standard_normal((n,n))*np.exp(-np.arange(n)/6)[None,:]   # decaying feature scales
X=rng.standard_normal((N,n))@Lc.T*0+rng.standard_normal((N,n))*np.exp(-np.arange(n)/8)[None,:]
wt=rng.standard_normal(n); y=(X@wt+0.3*rng.standard_normal(N)>0).astype(float)
def loss(W):
    Z=X@W.T; return (np.logaddexp(0,Z)-y[:,None]*Z).mean(0)
w0=np.zeros(n); h=1e-4
H=np.zeros((n,n)); p=0.5; H=(X.T*(p*(1-p)))@X/N
lam=np.linalg.eigvalsh(H); de=lam.sum()**2/(lam**2).sum()
print(f"(B) logistic: n={n}, d_eff(Hessian at 0) = {de:.2f}")
def runB(K,sig,c,iters=60,seed=0):
    r=np.random.default_rng(seed); w=np.zeros(n)
    for it in range(iters):
        E=r.standard_normal((K,n)); J=loss(w+sig*E)
        q=np.exp(-(J-J.min())/(c*J.std()+1e-300)); q/=q.sum(); w=w+sig*(q@E)
    return loss(w[None])[0]
for K in [16,64]:
    pred=np.sqrt(2*(K/de)**1.16) if K/de>2 else 1.8
    best=None; out=[]
    for c in cs+[0.5,0.7,1.0]:
        v=min(np.median([runB(K,s,c,seed=k) for k in range(4)]) for s in [0.1,0.2,0.4,0.8])
        out.append((1/c,v))
    bb=min(out,key=lambda z:z[1])
    print(f"   K={K} K/d_eff={K/de:.1f}: predicted b*={pred:.1f}; measured best b={bb[0]:.1f}  | "+" ".join(f"{b:.0f}:{v:.4f}" for b,v in out),flush=True)
