import numpy as np
from numpy.fft import fft2, ifft2, fftfreq
n=128; k=fftfreq(n)*2*np.pi; KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2
def blur(F,s): return np.real(ifft2(fft2(F)*np.exp(-K2*s*s/2)))
def count_min(F,prom=1e-6):
    c=F[1:-1,1:-1]; nb=[F[:-2,1:-1],F[2:,1:-1],F[1:-1,:-2],F[1:-1,2:],F[:-2,:-2],F[2:,2:],F[:-2,2:],F[2:,:-2]]
    m=np.ones_like(c,bool)
    for b in nb: m&=c<b-prom
    return m.sum()
rng=np.random.default_rng(0); X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
found=0
for trial in range(300):
    F=np.zeros((n,n))
    for _ in range(rng.integers(3,7)):
        cx,cy=rng.uniform(30,98,2); a,b=rng.uniform(1.5,10,2); th=rng.uniform(0,np.pi); A=rng.uniform(0.3,1)
        u=(X-cx)*np.cos(th)+(Y-cy)*np.sin(th); v=-(X-cx)*np.sin(th)+(Y-cy)*np.cos(th)
        F-=A*np.exp(-u*u/(2*a*a)-v*v/(2*b*b))
    sc=np.geomspace(0.5,20,60); cnt=[count_min(blur(F,s)) for s in sc]
    inc=[(sc[i],cnt[i-1],cnt[i]) for i in range(1,len(sc)) if cnt[i]>cnt[i-1]]
    if inc:
        found+=1
        if found<=4: print(f"trial {trial}: minima vs scale {cnt[:: 6]}  increases at {[(round(s,2),a,b) for s,a,b in inc[:3]]}")
print(f"trials with a NEW minimum created under Gaussian blur (2D): {found}/300")
