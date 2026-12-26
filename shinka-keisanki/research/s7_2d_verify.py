import numpy as np
exec(open('s6_2d_creation.py').read().split('rng=np.random')[0])
def minima(F,prom=1e-9):
    c=F[1:-1,1:-1]; m=np.ones_like(c,bool)
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            if dx or dy: m&=c<F[1+dx:n-1+dx,1+dy:n-1+dy]-prom
    return [tuple(p) for p in np.argwhere(m)+1]
def depth(F,p,r=4):
    x,y=p; W=F[max(x-r,0):x+r+1,max(y-r,0):y+r+1]
    ring=np.concatenate([W[0],W[-1],W[:,0],W[:,-1]]); return ring.min()-F[x,y]
rng=np.random.default_rng(0); X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
real=0; shown=0
for trial in range(300):
    F=np.zeros((n,n))
    for _ in range(rng.integers(3,7)):
        cx,cy=rng.uniform(30,98,2); a,b=rng.uniform(1.5,10,2); th=rng.uniform(0,np.pi); A=rng.uniform(0.3,1)
        u=(X-cx)*np.cos(th)+(Y-cy)*np.sin(th); v=-(X-cx)*np.sin(th)+(Y-cy)*np.cos(th)
        F-=A*np.exp(-u*u/(2*a*a)-v*v/(2*b*b))
    sc=np.geomspace(0.5,12,160); prev=None; ok=False
    for s in sc:
        G=blur(F,s); M=minima(G)
        if prev is not None:
            new=[p for p in M if all(abs(p[0]-q[0])+abs(p[1]-q[1])>3 for q in prev)]
            for p in new:
                dd=depth(G,p)
                # persistence: still present at 1.3*s ?
                G2=blur(F,1.3*s); M2=minima(G2); pers=any(abs(p[0]-q[0])+abs(p[1]-q[1])<=4 for q in M2)
                if dd>1e-4 and pers and 20<p[0]<108 and 20<p[1]<108:
                    ok=True
                    if shown<5: print(f"trial {trial}: new minimum at {p} born near scale {s:.2f}, depth {dd:.1e}, persists to 1.3x; minima {len(prev)}->{len(M)}"); shown+=1
                    break
        if ok: break
        prev=M
    real+=ok
print(f"verified creations (depth>1e-4, persistent, interior): {real}/300")
