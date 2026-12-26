import numpy as np
exec(open('e6_euler_poly.py').read().split('best=[]')[0])
# best per discriminant
from collections import defaultdict
bd=defaultdict(int)
for b in range(-100,101):
    for c in range(-3000,3001,1):
        if c%2==0: continue
        sc=score(b,c); D=b*b-4*c
        if sc>bd[D]: bd[D]=sc
top=sorted(bd.items(),key=lambda x:-x[1])[:8]
print("best score per discriminant:",top)
rng=np.random.default_rng(0)
def es(evals=15000,K=50,b_cap=0):
    m=np.array([rng.uniform(-100,100),rng.uniform(-3000,3000)]); sig=np.array([30.,800.]); used=0; best=(0,None)
    while used<evals:
        E=rng.standard_normal((K,2)); P=np.rint(m+sig*E).astype(int); P[:,1]|=1
        f=np.array([score(int(b),int(c)) for b,c in P],float); used+=K
        i=f.argmax()
        if f[i]>best[0]: best=(int(f[i]),tuple(P[i]))
        if f.std()>0:
            w=np.exp((f-f.max())/f.std()); w/=w.sum(); m=m+sig*(w@E)
        sig=np.maximum(sig*0.995,[1,2])
    return best
def rand(evals=15000):
    best=(0,None)
    for _ in range(evals):
        b=int(rng.integers(-100,101)); c=int(rng.integers(-1500,1501))*2+1; sc=score(b,c)
        if sc>best[0]: best=(sc,(b,c))
    return best
R=[es() for _ in range(20)]; Q=[rand() for _ in range(20)]
f=lambda L: (sum(1 for s,_ in L if s>=40), np.median([s for s,_ in L]))
print("ES     (15000 evals): found Euler-class (40) in %d/20, median best %.0f"%f(R)); print("   ",R[:6])
print("random (15000 evals): found Euler-class (40) in %d/20, median best %.0f"%f(Q)); print("   ",Q[:6])
