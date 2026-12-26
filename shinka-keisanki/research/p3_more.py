import numpy as np, json, mpmath as mp
exec(open('p2_explicit.py').read().split('u=np.linspace')[0])
u=np.linspace(2,11,4000)
triv=lambda u,sig: -sum(np.exp(-(2*k+0.5)*u+sig*sig*(2*k+0.5)**2/2) for k in range(1,30))
for sig in [0.1,0.02]:
    print(f"(1) sigma={sig}: with trivial zeros max|prime-zeros| = {abs(prime_side(u,sig)-zero_side(u,sig)-triv(u,sig)).max():.1e}")
# (2) spacing statistics of zeros (unfolded)
gg=g; N=lambda t: t/(2*np.pi)*np.log(t/(2*np.pi*np.e))+7/8
x=N(gg); s=np.diff(x); s/=s.mean()
h,e=np.histogram(s,bins=[0,0.25,0.5,0.75,1,1.25,1.5,1.75,2,3])
c=(e[1:]+e[:-1])/2
gue=lambda s: 32/np.pi**2*s*s*np.exp(-4*s*s/np.pi); poi=lambda s: np.exp(-s)
import math
def frac(f,a,b): 
    t=np.linspace(a,b,200); return np.trapezoid(f(t),t)
print("(2) spacing   zeros   GUE   Poisson")
for i in range(len(h)): print(f"   {e[i]:.2f}-{e[i+1]:.2f}  {h[i]/len(s):.3f}  {frac(gue,e[i],e[i+1]):.3f}  {frac(poi,e[i],e[i+1]):.3f}")
print(f"   fraction s<0.25: zeros {np.mean(s<0.25):.3f}, GUE {frac(gue,0,0.25):.3f}, Poisson {frac(poi,0,0.25):.3f}")
# (3) Borel-Pade for Z(g)=<exp(-g x^4/24)>
mp.mp.dps=50
def a(k): return mp.mpf(-1)**k/mp.mpf(24)**k*mp.fac2(4*k-1)/mp.factorial(k) if k>0 else mp.mpf(1)
for gval in [1,3]:
    gm=mp.mpf(gval)
    Z=mp.quad(lambda x: mp.exp(-x*x/2-gm*x**4/24),[-mp.inf,mp.inf])/mp.sqrt(2*mp.pi)
    out=[]
    for Nt in [6,10,16,24,32]:
        b=[a(k)/mp.factorial(k) for k in range(Nt+1)]
        p,q=mp.pade(b,Nt//2,Nt-Nt//2)
        B=lambda t: mp.polyval(p[::-1],t)/mp.polyval(q[::-1],t)
        val=mp.quad(lambda t: mp.exp(-t)*B(gm*t),[0,mp.inf])
        out.append((Nt,float(abs(val-Z))))
    print(f"(3) g={gval}: exact {float(Z):.12f}; Borel-Pade error by #terms: "+", ".join(f"{n}:{e:.1e}" for n,e in out))
