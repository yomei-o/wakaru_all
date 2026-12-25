import numpy as np
from math import factorial
# (1) correlation dimension of galaxy distribution: D2(r) = 3 + dln(1+xibar)/dlnr ; power-law xi = (r/r0)^-g
g,r0=1.8,5.0
xibar=lambda r: 3/(3-g)*(r/r0)**(-g)
for r in [1,5,10,20,50,80,100,200,500,1000]:
    xb=xibar(r); D2=3-g*xb/(1+xb); print(f"(1) r={r:5d} Mpc/h: xibar={xb:.2e}  D2 = {D2:.4f}  (3-D2 = {3-D2:.1e})")
rH=r0*((3/(3-g))*(g/0.03-1)**1)**(1/g) if False else None
# solve D2=2.97
from numpy import geomspace
rs=geomspace(1,1000,200001); D=3-g*xibar(rs)/(1+xibar(rs)); print(f"    D2 reaches 2.97 (1% of 3) at r = {rs[np.argmin(abs(D-2.97))]:.0f} Mpc/h  (WiggleZ measured homogeneity scale ~70-80 Mpc/h)")
# (2) zero-dimensional phi^4: Z(g)=<exp(-g x^4/24)>_gauss ; series sum_k (-g/24)^k/k! (4k-1)!!
def dfact(n): 
    return 1 if n<=0 else np.prod(np.arange(n,0,-2,dtype=float))
x=np.linspace(-12,12,400001)
for gg in [0.1,0.3,1.0]:
    Z=np.trapezoid(np.exp(-x*x/2-gg*x**4/24),x)/np.sqrt(2*np.pi)
    s=0; errs=[]
    for k in range(0,30):
        s+=(-gg/24)**k/factorial(k)*dfact(4*k-1); errs.append(abs(s-Z))
    kbest=int(np.argmin(errs))
    print(f"(2) g={gg}: exact Z={Z:.10f}; best truncation at order {kbest}, error {errs[kbest]:.1e}; error at order 29: {errs[-1]:.1e}; e^(-3/(2g)) = {np.exp(-1.5/gg):.1e}")
# (3) effective dimension of the MPPI LQ problem: participation ratio of Hessian eigenvalues
src=open('m3_mppi.py',encoding='utf-8').read().split('def run')[0]; exec(src)
n=T*m; u0=np.zeros(n); h=1e-2
E=np.eye(n)*h
f0=cost(u0[None])[0]; fp=cost(E); fm=cost(-E)
H=np.zeros((n,n))
for i in range(n):
    Ui=np.tile(E[i],(n,1))+E; H[i]=(cost(Ui)-fp[i]-fp+f0)/h/h
H=(H+H.T)/2; lam=np.linalg.eigvalsh(H); lam=lam[lam>0]
PR=lam.sum()**2/(lam**2).sum()
print(f"(3) LQ (MPPI test) Hessian: n={n}, eigenvalue range {lam.min():.2e}..{lam.max():.2e}, participation ratio d_eff = {PR:.2f}")
print(f"    top 5 eigenvalues share of trace: {np.sort(lam)[::-1][:5].sum()/lam.sum():.3f}")
print(f"    isotropic sphere: d_eff = n = {n}")
