import numpy as np
rng=np.random.default_rng(0)
me,mmu=0.51099895000,105.6583755          # MeV (PDG)
mtau,dtau=1776.93,0.09                    # PDG 2024
K=lambda m:(m[0]+m[1]+m[2])/(np.sqrt(m[0])+np.sqrt(m[1])+np.sqrt(m[2]))**2
print(f"K(pole) = {K([me,mmu,mtau]):.8f}  2/3-K = {2/3-K([me,mmu,mtau]):.2e}")
# tau mass predicted by Koide
from math import sqrt
a=sqrt(me)+sqrt(mmu); b=me+mmu
# solve (b+x^2)/(a+x)^2=2/3 for x=sqrt(mtau)
# 3b+3x^2 = 2a^2+4ax+2x^2 -> x^2-4ax+3b-2a^2=0
x=(4*a+np.sqrt(16*a*a-4*(3*b-2*a*a)))/2
print(f"Koide-predicted m_tau = {x*x:.4f} MeV vs measured {mtau} ± {dtau}  ->  {(mtau-x*x)/dtau:+.2f} sigma")
# --- power-law shift: running masses at common scale ~ M^(1+eps)
alpha=1/137.036; eps=3*alpha/(2*np.pi)
def Kp(p): return K([me**p,mmu**p,mtau**p])
dKdp=(Kp(1+1e-6)-Kp(1-1e-6))/2e-6
print(f"dK/dp at p=1: {dKdp:.4f};  one QED loop shifts p by eps={eps:.5f} -> dK={dKdp*eps:.2e}")
# which p makes K=2/3 exactly?
from numpy import linspace
ps=linspace(0.99,1.01,200001); Ks=np.array([Kp(p) for p in ps[::100]])
p0=ps[::100][np.argmin(abs(Ks-2/3))]
print(f"K=2/3 exactly at p = {p0:.6f}  (|p-1| = {abs(p0-1):.1e} = {abs(p0-1)/eps:.3f} of one QED loop); tau error -> p uncertainty ±{dtau/mtau*0.5/ (dKdp) * abs((Kp(1)-K([me,mmu,mtau+dtau]))/(dtau/mtau*0.5))*0 + abs(K([me,mmu,mtau+dtau])-Kp(1))/dKdp:.1e}")
# --- Foot/Brannen parametrization sqrt(m_i)=mu(1+sqrt2 cos(delta+2pi i/3))
s=np.sqrt([me,mmu,mtau]); mu=s.mean()
# fit delta: cos terms c_i=(s_i/mu-1)/sqrt2
c=(s/mu-1)/np.sqrt(2)
best=None
for d in np.linspace(0,2*np.pi,2000001):
    pass
# analytic: c_k = cos(delta + 2pi k/3) for k assigned; solve with tau as k=0
ang=[np.arccos(np.clip(ci,-1,1)) for ci in c]
print("cos values:",np.round(c,6))
# delta from tau (largest): cos(delta)=c_tau
dl=np.arccos(c[2]); print(f"delta (from tau) = {dl:.6f} rad;  2/9 = {2/9:.6f}  diff {dl-2/9:+.2e}")
# check consistency: electron & muon with delta + 2pi/3, delta+4pi/3 (some order)
for sgn in [1,-1]:
    pred=[np.cos(sgn*dl+2*np.pi/3),np.cos(sgn*dl+4*np.pi/3)]
    print("  pred cos for other two:",np.round(sorted(pred),6)," actual:",np.round(sorted(c[:2]),6))
# look-elsewhere: fraction of random delta in [0,2pi/3] within |diff| of some p/q (q<=12) 
fr=np.unique([p/q for q in range(1,13) for p in range(1,30) if p/q<2*np.pi/3])
tol=abs(dl-2/9)
r=rng.uniform(0,2*np.pi/3,200000)
hit=np.mean(np.min(np.abs(r[:,None]-fr[None,:]),axis=1)<tol)
print(f"  random delta within {tol:.1e} of a fraction p/q (q<=12): {hit:.3f}  ({len(fr)} fractions)")
# --- quarks (PDG MSbar: u,d,s at 2 GeV; c(mc), b(mb), t pole)
for name,m in [('up (u,c,t)',[2.16,1273,172570]),('down (d,s,b)',[4.70,93.5,4183])]:
    print(f"K {name} = {K(m):.4f}")
# --- neutrinos: normal ordering, find m1 with K=2/3
d21,d31=7.42e-5,2.515e-3
def Kn(m1): m2=np.sqrt(m1**2+d21); m3=np.sqrt(m1**2+d31); return K([m1,m2,m3]),m1+m2+m3
for m1 in np.geomspace(1e-5,0.1,7): print(f"   m1={m1:.1e} eV: K={Kn(m1)[0]:.4f}  sum={Kn(m1)[1]:.4f}")
m1s=np.geomspace(1e-7,0.2,400001); Kv=np.array([Kn(m)[0] for m in m1s[::50]])
print(f"   max K over m1 (normal ordering) = {Kv.max():.4f}  (2/3 reachable? {Kv.max()>=2/3 and Kv.min()<=2/3})")
# allow negative sqrt for lightest (Brannen's sign trick): K with -sqrt(m1)
def Kneg(m1):
    m2=np.sqrt(m1**2+d21); m3=np.sqrt(m1**2+d31)
    return (m1+m2+m3)/(-np.sqrt(m1)+np.sqrt(m2)+np.sqrt(m3))**2, m1+m2+m3
Kn2=np.array([Kneg(m)[0] for m in m1s]); i=np.argmin(abs(Kn2-2/3))
print(f"   with -sqrt(m1): K=2/3 at m1={m1s[i]:.2e} eV, sum m_nu = {Kneg(m1s[i])[1]:.4f} eV (DESI+CMB bound ~ <0.064-0.072 eV)")
