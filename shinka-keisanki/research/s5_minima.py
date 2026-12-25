import numpy as np
rng=np.random.default_rng(3)
n=4096; Lbox=400.0; x=(np.arange(n)-n//2)*Lbox/n; k=2*np.pi*np.fft.fftfreq(n,Lbox/n)
def cf(kind,s):
    t=np.abs(k)*s
    return {'gauss':np.exp(-t**2/2),'laplace':1/(1+t**2),'cauchy':np.exp(-t),'t2':(1+t)*np.exp(-t),'sinc2':np.clip(1-t/2,0,None)}[kind]
def count_min(f,thr):
    # hysteresis on a periodic signal: start from global max
    i0=int(np.argmax(f)); g=np.r_[f[i0:],f[:i0],f[i0]]
    cnt=0; state='down'; ext=g[0]
    for v in g:
        if state=='down':
            if v<ext: ext=v
            elif v>ext+thr: cnt+=1; state='up'; ext=v
        else:
            if v>ext: ext=v
            elif v<ext-thr: state='down'; ext=v
    return cnt
scales=np.geomspace(0.05,20,50); kinds=['gauss','laplace','cauchy','t2','sinc2']
NL=150; inc={kd:0 for kd in kinds}; ex={}
for trial in range(NL):
    K=rng.integers(3,9); c=rng.uniform(-60,60,K); w=rng.uniform(0.3,3,K); a=rng.uniform(0.3,2,K)*rng.choice([-1,1],K,p=[0.7,0.3])
    L=-(a[:,None]*np.exp(-(x[None,:]-c[:,None])**2/(2*w[:,None]**2))).sum(0)
    thr=1e-4*(L.max()-L.min()); F=np.fft.fft(L)
    for kd in kinds:
        cnt=[count_min(np.fft.ifft(F*cf(kd,s)).real,thr) for s in scales]
        d=np.diff(cnt)
        if np.any(d>0):
            inc[kd]+=1
            if kd not in ex: j=int(np.argmax(d>0)); ex[kd]=(trial,round(scales[j],2),cnt[j],cnt[j+1])
print(f"{NL} landscapes: fraction with a NEW minimum created as scale grows (hysteresis 1e-4 of range)")
for kd in kinds: print(f"  {kd:8s}: {inc[kd]/NL:.2f}   example {ex.get(kd)}",flush=True)
