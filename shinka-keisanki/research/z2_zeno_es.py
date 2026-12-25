import numpy as np
src=open('z1_zeno_es.py',encoding='utf-8').read().split('checks=')[0]
exec(src)
checks=[1000,4000,16000,32000]
def run2(kind,N=4000,eta=0.02):
    a,_=fisher(kind); th,z=6.0,1.0; out=[]
    for t in range(1,checks[-1]+1):
        u=sample(kind,N); Ly=L(th+z*u); Ly-=Ly.mean(); s=np.clip(logp_d(kind,u),-50,50)
        gth=(Ly*(-s)).mean()/z
        gz=(Ly*(-1+2*u*u/(1+u*u))).mean()/z      # Cauchy-type scale score, bounded
        th-=eta*z*z*gth/a; z*=np.exp(-eta*z*gz/0.5)
        if t in checks: out.append((abs(th-tstar),z))
    return out
for kind in ['cauchy','sinc2','t2','sinc4']:
    o=run2(kind)
    print(f"{kind:7s} (Cauchy-type scale rule): "+"  ".join(f"{e:.1e}(z={z:.0e})" for e,z in o),flush=True)
