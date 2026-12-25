import numpy as np
rng=np.random.default_rng(0)
# (1) Fisher metric ratio I_theta/I_z for p ∝ z^-1 (1+u^2)^-Delta, u=(x-th)/z  (d=1).  Claim: ratio = Delta  (=1 only for Cauchy)
u=np.linspace(-3000,3000,6_000_001)
for Delta in [1.0,1.5,2.0,3.0,10.0]:
    p=(1+u*u)**(-Delta); p/=np.trapz(p,u)
    s_th=2*Delta*u/(1+u*u)               # z * d/dth log p
    s_z=-1+2*Delta*u*u/(1+u*u)           # z * d/dz log p
    I1=np.trapz(p*s_th**2,u); I2=np.trapz(p*s_z**2,u); I12=np.trapz(p*s_th*s_z,u)
    print(f"(1) Delta={Delta:4}: z^2 I_th={I1:.4f}  z^2 I_z={I2:.4f}  ratio={I1/I2:.4f}  cross={I12:.1e}")
# Gaussian for comparison: ratio = 1/2
# (2) Mobius equivariance of Cauchy: X~Cauchy(w=th+iz)  =>  g(X) ~ Cauchy(g(w)) for g in SL(2,R)
def cauchy(w,n): return w.real+w.imag*np.tan(np.pi*(rng.random(n)-0.5))
w=0.7+0.4j; a,b,c,d=2.0,1.0,1.0,1.0   # det=1
X=cauchy(w,2_000_000); Y=(a*X+b)/(c*X+d)
w2=(a*w+b)/(c*w+d)
qs=[0.1,0.25,0.5,0.75,0.9]
emp=np.quantile(Y,qs); th=w2.real+w2.imag*np.tan(np.pi*(np.array(qs)-0.5))
print("(2) Mobius image quantiles  empirical:",np.round(emp,4)," Cauchy(g(w)) theory:",np.round(th,4))
# same test for Student-t Delta=2 (should FAIL)
def t_sample(w,n,Delta):
    nu=2*Delta-1; return w.real+w.imag*rng.standard_t(nu,n)/np.sqrt(nu)
Xt=t_sample(w,2_000_000,2.0); Yt=(a*Xt+b)/(c*Xt+d)
# best-fit t(Delta=2) to Yt by matching median & IQR, then compare tails
med=np.median(Yt); iqr=np.subtract(*np.quantile(Yt,[0.75,0.25]))
ref=t_sample(med+1j,2_000_000,2.0); ref=med+(ref-med)*iqr/np.subtract(*np.quantile(ref,[0.75,0.25]))
print("(2') t(Delta=2) image vs best symmetric t fit, quantiles 1%,10%,90%,99%:",np.round(np.quantile(Yt,[.01,.1,.9,.99]),3), np.round(np.quantile(ref,[.01,.1,.9,.99]),3))
