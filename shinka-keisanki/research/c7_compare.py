import numpy as np
src=open('c6_everpresent_desi.py',encoding='utf-8').read().split('def analyse')[0]
exec(src)
def cpl(a,w0,wa): return a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a))
zs=np.array([0.5,1.0,1.5]); az=1/(1+zs)
desi=cpl(az,-0.75,-0.86)
print("DESI DR2 (+CMB+DESY5 best fit w0=-0.75, wa=-0.86): rho_L(z)/rho_L(0) at z=0.5,1,1.5 =",np.round(desi,3))
for al in [1.0,2.0,3.0]:
    rec,keep=run(al,n=200000)
    a=np.array([r[0] for r in rec]); OL=np.array([r[1] for r in rec]).T; lnH=np.array([r[2] for r in rec]).T
    rho=OL*np.exp(2*lnH); ok=keep&(np.abs(OL[:,-1]-0.69)<0.03)
    idx=[np.argmin(abs(a-x)) for x in az]
    r=rho[ok][:,idx]/rho[ok][:,[-1]]
    near_L=np.all(abs(r-1)<0.2,axis=1).mean()
    near_D=np.all(abs(r-desi)<0.2,axis=1).mean()
    print(f"alpha={al}: N={ok.sum()} | median ratio {np.round(np.median(r,axis=0),2)} | 16-84% at z=1: [{np.percentile(r[:,1],16):.2f},{np.percentile(r[:,1],84):.2f}] | within ±0.2 of LCDM: {near_L:.3f}, of DESI: {near_D:.3f} | rho<0 at z=1: {(r[:,1]<0).mean():.2f}")
