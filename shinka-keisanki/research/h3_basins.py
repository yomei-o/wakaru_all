import numpy as np
exec(open('h2_conserved.py').read().split("print(\"start")[0])   # reuse F,dF,L,exact
# saddle points of J in bulk: roots of F'(w)=0 with Im w>0.  F'(w)=sum a_j/(w-p_j)^2, a_j=i A_j W_j, p_j=C_j - i W_j
a=1j*A*W; p=C-1j*W
P=np.poly1d([0j])
for j in range(3):
    t=np.poly1d([a[j]])
    for k in range(3):
        if k!=j: t=t*np.poly1d([1,-p[k]])**2
    P=P+t
roots=[r for r in P.roots if r.imag>1e-6]
print("bulk saddles of J (w):",np.round(roots,3)," G there:",np.round([F(np.array(r)).imag for r in roots],4))
# basin map from exact flow over a grid of starts
G0s=[];land=[]
for th0 in np.linspace(-3,10,27):
    for z0 in [0.3,0.7,1.5,3,6]:
        wf=exact(th0,z0,steps=60000,dt=3e-3); G0s.append(F(np.array(complex(th0,z0))).imag); land.append(C[np.argmin(abs(wf.real-C))])
G0s=np.array(G0s);land=np.array(land)
for c in C:
    g=G0s[land==c]
    if len(g): print(f"starts landing in well {c}: n={len(g):3d}, G0 range [{g.min():+.4f}, {g.max():+.4f}]")
# Gaussian natural-gradient ES contrast: is G conserved? (Fisher (dth^2+2dsig^2)/sig^2)
rng=np.random.default_rng(1)
def gauss_es(th,s,N=400,eta=0.05,T=20000):
    for t in range(T):
        e=rng.standard_normal(N); Ly=L(th+s*e); Ly-=Ly.mean()
        gth=(Ly*e).mean()/s; gs=(Ly*(e*e-1)).mean()/s
        th-=eta*s*s*gth; s*=np.exp(-eta*0.5*s*gs)
        if s<1e-3: break
    return th
for th0,z0 in [(0.5,2.0),(1.5,3.0)]:
    G0=F(np.array(complex(th0,z0))).imag; tf=gauss_es(th0,z0); 
    print(f"Gaussian NES from ({th0},{z0}): G0={G0:+.4f} -> lands th={tf:+.3f}, G(th,0)={F(np.array(complex(tf,0))).imag:+.4f}")
