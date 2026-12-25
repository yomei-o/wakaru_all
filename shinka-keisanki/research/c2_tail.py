import numpy as np
rng=np.random.default_rng(3)
L0,a,sig,N,eta=1.0,1.0,0.05,2,0.002
L=lambda x: L0+0.5*a*x*x
c=2*N*sig**2/eta
R,T=4000,150000; th=np.zeros(R); xs=[]
for t in range(T):
    e=rng.standard_normal((R,N)); Ly=L(th[:,None]+sig*e)
    th=th-eta*(Ly*e).mean(1)/sig
    if t>20000 and t%50==0: xs.append(th.copy())
x=np.abs(np.concatenate(xs))
g=np.linspace(0,400,4_000_001); p=L(g)**-2*np.exp(c/L(g)); cdf=np.cumsum(p)/p.sum()
print(f"c={c}")
for q in [1,2,4,8,16]:
    emp=np.mean(x>q); th_=1-np.interp(q,g,cdf)
    print(f"  P(|th|>{q:2d}): empirical={emp:.2e}  theory={th_:.2e}")
