# Benchmark: same (mu/mu,lambda)-ES, only the mutation radial law changes (Gaussian / multivariate t3 / Cauchy). Step size by success rule.
import numpy as np
d=10
def sphere(x): return (x**2).sum(-1)
def rosen(x): return (100*(x[...,1:]-x[...,:-1]**2)**2+(1-x[...,:-1])**2).sum(-1)
def rastrigin(x): return 10*d+(x**2-10*np.cos(2*np.pi*x)).sum(-1)
def ackley(x): return -20*np.exp(-0.2*np.sqrt((x**2).mean(-1)))-np.exp(np.cos(2*np.pi*x).mean(-1))+20+np.e
def schwefel(x): return 418.9829*d-(x*np.sin(np.sqrt(np.abs(x)))).sum(-1)
F={'sphere':(sphere,5.0),'rosenbrock':(rosen,2.0),'rastrigin':(rastrigin,5.12),'ackley':(ackley,30.0),'schwefel':(schwefel,500.0)}
def mut(kind,rng,n):
    g=rng.standard_normal((n,d))
    if kind=='gauss': return g
    nu={'t3':3,'cauchy':1}[kind]
    return g/np.sqrt(rng.chisquare(nu,(n,1))/nu)
def es(f,box,kind,seed,lam=40,mu=10,evals=40000):
    rng=np.random.default_rng(seed); m=rng.uniform(-box,box,d); s=box/3; best=f(m)
    w=np.log(mu+0.5)-np.log(np.arange(1,mu+1)); w/=w.sum()
    for it in range(evals//lam):
        U=mut(kind,rng,lam); X=np.clip(m+s*U,-box,box); fx=f(X)
        best=min(best,fx.min()); fm=f(m)
        succ=np.mean(fx<fm)
        idx=np.argsort(fx)[:mu]; m=w@X[idx]
        s*=np.exp(0.2*(succ-0.2)/0.8)   # success rule
        s=max(s,1e-12)
    return best
print(f"d={d}, 40000 evaluations, median best f over 15 runs (and fraction reaching global basin)")
for name,(f,box) in F.items():
    out=[]
    for kind in ['gauss','t3','cauchy']:
        r=np.array([es(f,box,kind,s) for s in range(15)])
        thr={'sphere':1e-8,'rosenbrock':1e-2,'rastrigin':1.0,'ackley':1e-2,'schwefel':150.0}[name]
        out.append(f"{kind}: {np.median(r):.2e} ({np.mean(r<thr):.2f})")
    print(f"{name:10s} | "+" | ".join(out),flush=True)
