import numpy as np
from fractions import Fraction
rng=np.random.default_rng(0); M=20_000_000
me,mmu,mtau=0.51099895,105.6583755,1776.86; dtau=0.12
K=lambda m: m.sum(-1)/np.sqrt(m).sum(-1)**2
Kobs=K(np.array([me,mmu,mtau])); dK=abs(K(np.array([me,mmu,mtau+dtau]))-Kobs)
print(f"K_lepton = {Kobs:.7f}, 2/3 diff = {Kobs-2/3:+.1e}, exp. uncertainty dK = {dK:.1e}")
# null: three masses log-uniform spanning the observed range (e .. tau, ~3.5 decades), or 6 decades
fr=sorted({Fraction(p,q) for q in range(1,11) for p in range(q//3+1,q+1) if Fraction(1,3)<Fraction(p,q)<1})
print("simple fractions in (1/3,1), denom<=10:",len(fr))
for span in [3.54,6.0]:
    m=10**(rng.random((M,3))*span); k=K(m)
    tol=max(abs(Kobs-2/3),dK)
    p1=np.mean(np.abs(k-2/3)<tol)
    pany=np.mean(np.min(np.abs(k[:,None]-np.array([float(f) for f in fr])[None,:]),1)<tol) if M<=2_000_000 else None
    sub=k[:2_000_000]; pany=np.mean(np.min(np.abs(sub[:,None]-np.array([float(f) for f in fr])[None,:]),1)<tol)
    print(f"span {span} decades: P(|K-2/3|<{tol:.1e}) = {p1:.2e};  P(near ANY simple fraction) = {pany:.2e}; density of K at 2/3 = {np.mean(np.abs(k-2/3)<0.005)/0.01:.2f}")
# quark triples
q={'u':2.16e-3,'d':4.70e-3,'s':93.5e-3,'c':1.273,'b':4.183,'t':172.57}
for tri in [('u','d','s'),('c','b','t'),('s','c','b'),('u','c','t'),('d','s','b')]:
    print(tri, f"K = {K(np.array([q[x] for x in tri])):.4f}")
