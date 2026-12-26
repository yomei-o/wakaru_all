import mpmath as mp
mp.mp.dps=60
def a(k): return mp.mpf(-1)**k/mp.mpf(24)**k*mp.fac2(4*k-1)/mp.factorial(k) if k>0 else mp.mpf(1)
print("k   -a_{k+1}/(k a_k)   (-> 1/S, S = instanton action)")
for k in [5,10,20,40,80,160]:
    r=-a(k+1)/a(k)/k; print(f"{k:4d}  {float(r):.6f}   S_est = {float(1/r):.5f}")
# Richardson extrapolation of S
ks=list(range(100,106)); S=[1/(-a(k+1)/a(k)/k) for k in ks]
# fit S_k = S + c/k
S_inf=(ks[-1]*S[-1]-ks[0]*S[0])/(ks[-1]-ks[0]); print("Richardson S =",float(S_inf))
# Pade poles of Borel transform
b=[a(k)/mp.factorial(k) for k in range(41)]
p,q=mp.pade(b,20,20); roots=mp.polyroots(q[::-1],maxsteps=400,extraprec=200)
re=sorted([r for r in roots if abs(mp.im(r))<1e-6 and mp.re(r)<0],key=lambda r:-mp.re(r))
print("Borel-Pade real negative poles (nearest):",[round(float(mp.re(r)),5) for r in re[:4]])
