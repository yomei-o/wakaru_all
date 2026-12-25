# Claim (d=1): mutation density p(u) ∝ (1+u^2)^(-Delta)  (Student-t, nu=2Delta-1), scale z.
# Mode L=cos(k th):  E[L(th+z u)] = cos(k th) * chi(kz),  chi(s) = 2^{1-n}/Gamma(n) s^n K_n(s),  n = Delta - 1/2
# Then phi = z^{1-Delta} E[L] = const * z^{1/2} K_n(kz) cos(k th) solves  z^2(phi_zz+phi_thth) - Delta(Delta-1) phi = 0  (Euclidean AdS2 KG)
import numpy as np
from math import gamma
def K(n,s):
    t=np.linspace(0,20,200001); f=np.exp(-s*np.cosh(t))*np.cosh(n*t); return np.trapz(f,t)
def chi_num(Delta,s):
    u=np.linspace(0,4000,8_000_001); p=(1+u*u)**(-Delta)
    return np.trapz(p*np.cos(s*u),u)/np.trapz(p,u)
print("1) characteristic function of t-mutation vs AdS Bessel profile")
for Delta in [1.0,1.5,2.0,3.0]:
    n=Delta-0.5
    for s in [0.3,1.0,3.0]:
        a=chi_num(Delta,s); b=2**(1-n)/gamma(n)*s**n*K(n,s)
        print(f"  Delta={Delta} s={s}: numeric={a:.6f}  AdS-Bessel={b:.6f}")
print("2) PDE residual of phi=z^{1/2}K_n(kz)cos(k th)")
for Delta in [1.5,2.0,3.0]:
    n=Delta-0.5;k=2.0;th=0.4
    phi=lambda z,t: np.sqrt(z)*K(n,k*z)*np.cos(k*t)
    for z in [0.3,1.0]:
        h=1e-3;p0=phi(z,th)
        res=z*z*((phi(z+h,th)-2*p0+phi(z-h,th))/h**2+(phi(z,th+h)-2*p0+phi(z,th-h))/h**2)-Delta*(Delta-1)*p0
        print(f"  Delta={Delta} z={z}: residual/phi={res/p0:+.1e}")
print("3) control: Gaussian mutation chi=exp(-s^2/2) is NOT of AdS form; Gaussian = Delta->inf limit with z^2/(2Delta)=sigma^2:")
for Delta in [5,20,100]:
    n=Delta-0.5; sig=1.0; z=sig*np.sqrt(2*Delta); s=1.0*z
    print(f"  Delta={Delta}: chi_t={2**(1-n)/gamma(n)*s**n*K(n,s):.5f}   gaussian={np.exp(-0.5):.5f}")
