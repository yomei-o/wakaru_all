import numpy as np
w0=1.0; wp=3.0; gam=0.5; g2=0.02
Gf=lambda x: g2/np.pi*gam/((x-wp)**2+gam**2)
# self-energy for Lorentzian bath (analytic, upper half plane): Sigma(E) = g2/(E - wp + i gam)
Sig=lambda E: g2/(E-wp+1j*gam)
M=6000; wk=np.linspace(-30,40,M); d=wk[1]-wk[0]; gk=np.sqrt(Gf(wk)*d)
H=np.zeros((M+1,M+1)); H[0,0]=w0; H[1:,1:]=np.diag(wk); H[0,1:]=gk; H[1:,0]=gk
E,V=np.linalg.eigh(H); p0=np.abs(V[0,:])**2
print(" tau   rate sim/GR   -2ImSigma(w0+i/tau)/GR  |  shift sim   ReSigma(w0+i/tau)   ReSigma(w0) (Lamb)")
GR=2*np.pi*Gf(w0)
for tau in [5,10,20,50]:
    c=np.sum(p0*np.exp(-1j*E*tau))
    rate=-2*np.log(abs(c))/tau
    shift=-(np.angle(c*np.exp(1j*w0*tau)))/tau
    S=Sig(w0+1j/tau)
    # note: Cauchy-smoothed G at z equals -(1/pi) Im Sigma(w0+iz) for Sigma=∫G/(E-w)
    print(f"{tau:5.0f}   {rate/GR:8.4f}       {-2*S.imag/GR:8.4f}            |  {shift:+.5f}     {S.real:+.5f}          {Sig(w0+1e-9j).real:+.5f}")
