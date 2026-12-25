# Minimal everpresent-Lambda (Sorkin / Ahmed-Dodelson-Greene-Sorkin style):
# Lambda = alpha*S/V, S = sum of V random signs (Brownian in V), V ~ H^-4 (Planck units).
# s=S/sqrt(V) is OU in u=lnV:  ds = -s/2 du + sqrt(du) xi ;  Omega_L = alpha*s/3 ; H^2 = rho_m+r / (1-Omega_L)
import numpy as np
rng=np.random.default_rng(1)
def run(alpha,n=200000,lna0=-12.0,nstep=2400):
    lna=np.linspace(lna0,0.0,nstep+1); d=lna[1]-lna[0]
    s=rng.standard_normal(n)   # stationary start
    arec=np.exp(lna); 
    rho=lambda a: a**-3+ (a**-4)/3400.0
    lnH=0.5*np.log(rho(arec[0]))-0.5*np.log(np.clip(1-alpha*s/3,1e-6,None))
    keep=np.ones(n,bool)
    OmL=np.empty((n,0))
    rec_idx=np.where(arec>=0.3)[0]; rec=[]
    for k in range(1,nstep+1):
        a=arec[k]
        OL=alpha*s/3
        bad=OL>=0.97; keep&=~bad; OL=np.minimum(OL,0.96)
        lnHn=0.5*np.log(rho(a))-0.5*np.log(1-OL)
        du=np.maximum(4*(lnH-lnHn),0.0)
        s=s-0.5*s*du+np.sqrt(du)*rng.standard_normal(n)
        lnH=np.minimum(lnH,lnHn) if False else lnHn
        if k in set(rec_idx): rec.append((a,alpha*s/3,lnHn))
    return rec,keep
def analyse(alpha):
    rec,keep=run(alpha)
    a=np.array([r[0] for r in rec]); OL=np.array([r[1] for r in rec]).T; lnH=np.array([r[2] for r in rec]).T
    rhoL=OL*np.exp(2*lnH)
    ok=keep&(np.abs(OL[:,-1]-0.69)<0.03)
    sel=a>=0.4
    pos=ok&np.all(rhoL[:,sel]>0,axis=1)
    # fit CPL: ln(rho/rho0) = -3(1+w0+wa) ln a - 3 wa (1-a)
    A=np.vstack([-3*np.log(a[sel]),-3*(np.log(a[sel])+(1-a[sel]))]).T  # coefficients for (1+w0) and wa
    y=np.log(rhoL[pos][:,sel]/rhoL[pos][:,[-1]]).T
    coef,*_=np.linalg.lstsq(A,y,rcond=None)
    w0=coef[0]-1; wa=coef[1]
    desi=(w0>-0.85)&(w0<-0.62)&(wa>-1.3)&(wa<-0.4)
    q=(w0>-1)&(wa<0)
    print(f"alpha={alpha}: realisations with Omega_L(today)=0.69±0.03: {ok.sum()} ; rho_L>0 for z<1.5: {pos.sum()}")
    print(f"   w0: median {np.median(w0):+.2f}, 16-84% [{np.percentile(w0,16):+.2f},{np.percentile(w0,84):+.2f}] ; wa: median {np.median(wa):+.2f}, [{np.percentile(wa,16):+.2f},{np.percentile(wa,84):+.2f}]")
    print(f"   fraction w0>-1 & wa<0 (DESI quadrant): {q.mean():.2f} ; inside DESI-like box (w0 -0.85..-0.62, wa -1.3..-0.4): {desi.mean():.3f}")
    print(f"   corr(w0,wa) = {np.corrcoef(w0,wa)[0,1]:+.2f} ; |w0+1|<0.05 & |wa|<0.2 (LCDM-like): {((abs(w0+1)<0.05)&(abs(wa)<0.2)).mean():.3f}")
    return w0,wa
res={}
for al in [1.0,2.0,3.0]:
    res[al]=analyse(al)
np.savez('c6_out.npz',**{f"w0_{k}":v[0] for k,v in res.items()},**{f"wa_{k}":v[1] for k,v in res.items()})
