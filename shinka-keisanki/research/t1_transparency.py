import numpy as np
kB=1.380649e-23; h=6.62607015e-34; c=2.99792458e8; eV=1.602176634e-19
# (1) Landauer: absorbing one visible photon at room temperature
for lam in [450e-9,550e-9,650e-9]:
    E=h*c/lam; S=E/(kB*293); print(f"(1) photon {lam*1e9:.0f} nm: E={E/eV:.2f} eV -> entropy {S:.0f} k_B = {S/np.log(2):.0f} bits erased")
# (2) coarse graining: molecules per wavelength^3
nw=3.34e28  # water molecules per m^3
for lam in [500e-9]:
    print(f"(2) water molecules in a (lambda/n)^3 cube at 500 nm: {nw*(lam/1.337)**3:.1e} -> 1/sqrt(N) = {1/np.sqrt(nw*(lam/1.337)**3):.1e}")
# (3) Einstein-Smoluchowski scattering of pure water (density fluctuations)
T=293.15; kT=kB*T; kappa=4.59e-10  # 1/Pa isothermal compressibility
def bwater(lam,n=1.337,delta=0.039):
    rho_deps=(n**2-1)*(n**2+2)/3        # Lorentz-Lorenz estimate of rho d(eps)/d(rho)
    R90=(np.pi**2/(2*lam**4))*kT*kappa*rho_deps**2   # Rayleigh ratio for unpolarized light
    cab=(6+6*delta)/(6-7*delta)
    return (16*np.pi/3)*R90*cab
for lam,meas in [(400e-9,0.0058),(500e-9,0.0022),(600e-9,0.0011)]:
    print(f"(3) water scattering b({lam*1e9:.0f} nm) = {bwater(lam):.4f} /m   (Morel pure water ~{meas} /m)  -> scattering length {1/bwater(lam):.0f} m")
# (4) silica fiber Rayleigh loss from frozen-in density fluctuations at fictive temperature
def fiber(lam,n=1.444,p=0.27,Tf=1500,kap=7.0e-11):
    a=(8*np.pi**3/(3*lam**4))*n**8*p**2*kB*Tf*kap   # 1/m
    return a*4.343*1e3                              # dB/km
for lam in [850e-9,1310e-9,1550e-9]:
    print(f"(4) silica Rayleigh loss at {lam*1e9:.0f} nm (T_f=1500 K): {fiber(lam):.3f} dB/km")
print("    measured best fibers: ~0.14-0.15 dB/km at 1550 nm (Rayleigh part ~0.12), ~0.3 dB/km at 1310 nm, ~2 dB/km at 850 nm")
print(f"    if the glass were frozen at room temperature instead (T_f=300 K): {fiber(1550e-9,Tf=300):.3f} dB/km")
# (5) O-H stretch overtone ladder (Morse oscillator) -> why water absorbs red
hbar=1.054571817e-34; amu=1.66053907e-27
mu=amu*16*1.008/(16+1.008)
we=3832e2; wexe=84e2   # cm^-1 -> m^-1 (approx. local-mode O-H gas-phase values)
De=(we**2/(4*wexe))*h*c; a=np.sqrt( (2*np.pi*c*we)**2*mu/(2*De) )
N=3000; x=np.linspace(-0.4e-10,3.0e-10,N); dx=x[1]-x[0]
V=De*(1-np.exp(-a*x))**2
T=-(hbar**2/(2*mu*dx**2))*(np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)-2*np.eye(N))
E,psi=np.linalg.eigh(T+np.diag(V)); psi/=np.sqrt(dx)
nu=(E-E[0])/(h*c)/100   # cm^-1
# dipole function: mu(x) = x*exp(-x/x0) style (electrical anharmonicity) and linear for comparison
for name,dip in [('linear dipole',x),('dipole x*exp(-x/0.6A)',x*np.exp(-x/0.6e-10))]:
    I=[ (np.sum(psi[:,0]*dip*psi[:,v])*dx)**2*nu[v] for v in range(1,7)]
    I=np.array(I)/I[0]
    print(f"(5) {name}: overtone v: wavelength(nm) / rel. intensity")
    print("    "+"  ".join(f"v={v}:{1e7/nu[v]:.0f}nm/{I[v-1]:.1e}" for v in range(1,7)))
print("    measured water absorption (1/m): 2900nm ~1.2e6, 1450nm ~2.6e3, 970nm ~45, 740nm ~2.7, 600nm ~0.22, 500nm ~0.02")
meas=np.array([1.2e6,2.6e3,45,2.7,0.22]); print("    measured ratios to v=1:", " ".join(f"{m/meas[0]:.1e}" for m in meas))
