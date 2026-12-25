import numpy as np
w=np.linspace(-200,200,2000001); dw=w[1]-w[0]
w0=1.0; wp=3.0; gam=0.5; g2=0.02
Gf=lambda x: g2/np.pi*gam/((x-wp)**2+gam**2)
G=Gf(w); G0=Gf(w0)
def sinc_smooth(tau): D=w-w0; x=D*tau/2; return np.sum(G*tau/(2*np.pi)*np.sinc(x/np.pi)**2)*dw
def cauchy_smooth(z): return np.sum(G*(z/np.pi)/((w-w0)**2+z*z))*dw
def gauss_smooth(s): return np.sum(G*np.exp(-(w-w0)**2/(2*s*s)))*dw/np.sqrt(2*np.pi)/s
# fractional Laplacian (-Δ)^{1/2} G(w0) = (1/pi) p.v. Int (G(w0)-G(w))/(w0-w)^2 dw
m=np.abs(w-w0)>1e-6
half=np.sum((G0-G[m])/(w[m]-w0)**2)*dw/np.pi
C=-half/G0
print(f"predicted 1/tau coefficient C = -(-Δ)^(1/2)G/G = {C:.3f}")
print(" tau   sinc²(Zeno)   Cauchy z=1/tau   Gaussian σ=√2/tau   G(1+C/tau)")
for tau in [0.5,1,2,5,10,20,100]:
    print(f"{tau:5.1f}   {sinc_smooth(tau)/G0:8.3f}     {cauchy_smooth(1/tau)/G0:8.3f}        {gauss_smooth(np.sqrt(2)/tau)/G0:8.3f}         {1+C/tau:8.3f}")
# analytic for Lorentzian bath: Cauchy-smoothing of a Lorentzian is a Lorentzian of width gam+z (exact)
z=0.2; print(f"check: Cauchy smoothing exact = Lorentzian width gam+z: {cauchy_smooth(z):.6e} vs {g2/np.pi*(gam+z)/((w0-wp)**2+(gam+z)**2):.6e}")
# harmonic (AdS) interpretation: u(w0,z)=Poisson extension; the Zeno-measured rate at large tau ~ 2π u(w0, 1/tau)
