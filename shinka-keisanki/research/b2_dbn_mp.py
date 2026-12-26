import mpmath as mp, numpy as np, time
mp.mp.dps=40
def Phi(u):
    return mp.fsum((2*mp.pi**2*n**4*mp.e**(9*u)-3*mp.pi*n**2*mp.e**(5*u))*mp.e**(-mp.pi*n**2*mp.e**(4*u)) for n in range(1,6))
# Gauss-Legendre on [0,1.0] (Phi ~ e^{-pi e^{4u}} negligible beyond)
nodes=200; xs,ws=np.polynomial.legendre.leggauss(nodes)
U=[mp.mpf(0.5)*(mp.mpf(float(x))+1) for x in xs]; W=[mp.mpf(0.5)*mp.mpf(float(w)) for w in ws]
PW=[Phi(u)*w for u,w in zip(U,W)]
def H(t,x):
    return mp.fsum(p*mp.e**(t*u*u)*mp.cos(x*u) for p,u in zip(PW,U))
t0=time.time()
print("check t=0 zero at x=2*14.134725:", mp.nstr(H(0,2*14.134725),5), mp.nstr(H(0,2*14.0),5))
G=np.linspace(10,40,601)
res={}
for t in [0,-1,-2,-2.5,-3,-3.5,-4,-6,-8,-10,-13,-16,-20,-25]:
    v=[H(t,2*g) for g in G]; s=[i for i in range(len(G)-1) if mp.sign(v[i])!=mp.sign(v[i+1])]
    zs=[round(float((G[i]+G[i+1])/2),2) for i in s]; res[t]=zs
    print(f"t={t:6}: zeros gamma in [10,40]: {zs}",flush=True)
print(f"({time.time()-t0:.0f}s)")
