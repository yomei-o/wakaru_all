import numpy as np
src=open('s3_minima.py',encoding='utf-8').read()
pre=src.split('scales=np.geomspace')[0]
# regenerate the same landscapes (same rng sequence) to get examples 2 (laplace) and 7 (t2)
exec(pre.replace('n=2048; Lbox=200.0','n=2048; Lbox=200.0'))
land=[]
for trial in range(10):
    K=rng.integers(3,9); c=rng.uniform(-60,60,K); w=rng.uniform(0.3,3,K); a=rng.uniform(0.3,2,K)*rng.choice([-1,1],K,p=[0.7,0.3]); land.append((c,w,a))
for (nn,LB) in [(2048,200.0),(16384,1600.0)]:
    x=(np.arange(nn)-nn//2)*LB/nn; k=2*np.pi*np.fft.fftfreq(nn,LB/nn)
    def cf(kind,s):
        t=np.abs(k)*s; return {'gauss':np.exp(-t**2/2),'laplace':1/(1+t**2),'cauchy':np.exp(-t),'t2':(1+t)*np.exp(-t)}[kind]
    for trial,kd in [(2,'laplace'),(7,'t2'),(7,'cauchy'),(7,'gauss')]:
        c,w,a=land[trial]; L=-(a[:,None]*np.exp(-(x[None,:]-c[:,None])**2/(2*w[:,None]**2))).sum(0); F=np.fft.fft(L)
        for rel in [1e-7,1e-4]:
            thr=rel*(L.max()-L.min()); sc=np.geomspace(0.05,20,200)
            cnt=[count_min(np.fft.ifft(F*cf(kd,s)).real,thr) for s in sc]; d=np.diff(cnt)
            ups=[(round(sc[j+1],3),cnt[j],cnt[j+1]) for j in np.where(d>0)[0]][:3]
            print(f"box {LB:6.0f}  {kd:8s} landscape {trial} thr {rel:.0e}: increases {ups}")
