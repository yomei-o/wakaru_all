import numpy as np
from numpy.fft import fft2, ifft2, fftfreq
n=128; k=fftfreq(n)*2*np.pi; KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2
def blur(F,s): return np.real(ifft2(fft2(F)*np.exp(-K2*s*s/2)))
def minima(F):
    c=F[1:-1,1:-1]; m=np.ones_like(c,bool)
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            if dx or dy: m&=c<F[1+dx:n-1+dx,1+dy:n-1+dy]
    return [tuple(int(v) for v in p) for p in np.argwhere(m)+1]
def depth(F,p,r=4):
    x,y=p; W=F[x-r:x+r+1,y-r:y+r+1]; ring=np.concatenate([W[0],W[-1],W[:,0],W[:,-1]]); return ring.min()-F[x,y]
rng=np.random.default_rng(0); X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
F=np.zeros((n,n)); blobs=[]
for _ in range(rng.integers(3,7)):
    cx,cy=rng.uniform(30,98,2); a,b=rng.uniform(1.5,10,2); th=rng.uniform(0,np.pi); A=rng.uniform(0.3,1)
    blobs.append((round(cx,1),round(cy,1),round(a,2),round(b,2),round(th,2),round(A,2)))
    u=(X-cx)*np.cos(th)+(Y-cy)*np.sin(th); v=-(X-cx)*np.sin(th)+(Y-cy)*np.cos(th)
    F-=A*np.exp(-u*u/(2*a*a)-v*v/(2*b*b))
print("blobs (cx,cy,a,b,theta,A):",blobs)
for s in [0.5,1.0,1.4,1.5,1.55,1.6,1.65,1.8,2.2,3.0,4.0]:
    G=blur(F,s); M=[p for p in minima(G) if 40<=p[0]<60 and 24<=p[1]<44]
    print(f"s={s:5.2f}: minima in window {M} depth {[f'{depth(G,p):.1e}' for p in M]}")
