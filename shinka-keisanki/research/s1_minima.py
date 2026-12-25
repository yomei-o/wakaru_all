# Does smoothing ever CREATE new local minima as the scale grows? (1D, periodic, FFT)
import numpy as np
rng=np.random.default_rng(3)
n=8192; Lbox=200.0; x=(np.arange(n)-n//2)*Lbox/n; k=2*np.pi*np.fft.fftfreq(n,Lbox/n)
from math import gamma
def cf(kind,s):
    t=np.abs(k)*s
    if kind=='gauss': return np.exp(-t**2/2)
    if kind=='laplace': return 1/(1+t**2)
    if kind=='cauchy': return np.exp(-t)
    if kind=='t2': return (1+t)*np.exp(-t)          # Student-t Δ=2 (n=3/2): CF (1+|t|)e^{-|t|}
    if kind=='sinc2': return np.clip(1-t/2,0,None)  # Fejér: triangle
def count_min(f):
    d=np.diff(np.r_[f[-1],f,f[0]])
    tol=1e-10*(f.max()-f.min()+1e-300)
    left=d[:-1]; right=d[1:]
    return int(np.sum((left< -tol)&(right> tol)))
scales=np.geomspace(0.05,20,120)
kinds=['gauss','laplace','cauchy','t2','sinc2']
NL=300; inc={kd:0 for kd in kinds}; maxinc={kd:0 for kd in kinds}; example=None
for trial in range(NL):
    K=rng.integers(3,9); c=rng.uniform(-60,60,K); w=rng.uniform(0.2,3,K); a=rng.uniform(0.3,2,K)*rng.choice([-1,1],K,p=[0.7,0.3])
    L=-(a[:,None]*np.exp(-(x[None,:]-c[:,None])**2/(2*w[:,None]**2))).sum(0)
    F=np.fft.fft(L)
    for kd in kinds:
        cnt=[count_min(np.fft.ifft(F*cf(kd,s)).real) for s in scales]
        dif=np.diff(cnt)
        if np.any(dif>0):
            inc[kd]+=1; maxinc[kd]=max(maxinc[kd],dif.max())
            if kd=='cauchy' and example is None: example=(trial,c,w,a,scales[np.argmax(dif>0)],cnt)
print(f"{NL} random landscapes, {len(scales)} scales each: fraction where the number of minima INCREASES at some scale")
for kd in kinds: print(f"  {kd:8s}: {inc[kd]/NL:.3f}   (max jump {maxinc[kd]})")
if example: print("example (cauchy):",example[0],"first increase at scale",round(example[4],3),"counts:",example[5][:60])
