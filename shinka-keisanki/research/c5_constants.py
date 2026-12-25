import numpy as np
# (1) alpha depends on the resolution: 1-loop running with charged fermions (leptons + quarks with color), thresholds at masses
a0=1/137.035999
ferm=[(0.000511,1,1),(0.10566,1,1),(1.777,1,1),(0.0022,4/9,3),(0.0047,1/9,3),(0.095,1/9,3),(1.27,4/9,3),(4.18,1/9,3)]  # GeV, Q^2, Nc
def inv_alpha(mu):
    s=1/a0
    for m,Q2,Nc in ferm:
        if mu>m: s-=2/(3*np.pi)*Nc*Q2*np.log(mu/m)
    return s
for mu in [1e-3,1,91.19,1e3,1.22e19]:
    print(f"(1) 1/alpha at {mu:.3g} GeV (naive quark masses) = {inv_alpha(mu):.1f}")
print("    measured 1/alpha(M_Z) = 127.95 (light quarks need hadronic data; naive estimate is rough)")
# (2) what 'computer noise' would predict: relative noise 1/sqrt(N_ops), N_ops ~ (t/t_P)^2
tP=5.39e-44; t0=4.35e17
for t,name in [(t0,'today'),(t0-1.8e9*3.156e7,'Oklo (1.8 Gyr ago)'),(1e-6*3.156e7*0+3.8e5*3.156e7,'CMB')]:
    N=(t/tP)**2; print(f"(2) {name}: N_ops ~ {N:.1e}, 1/sqrt(N) = {1/np.sqrt(N):.1e}")
print("    rate today ~ (1/sqrt N)/t0 per s ->", f"{tP/t0/t0*3.156e7:.1e} per yr")
print("    clock bound |dalpha/dt|/alpha < ~1e-18 /yr ; Oklo |Delta alpha/alpha| < ~1e-8 ; quasars ~1e-6 ; CMB/BBN ~1e-3..1e-2")
# (3) Planck-scale 'pixels' -> energy-dependent speed of light (linear): dt = (E/E_QG) * K(z)/H0
H0=67.7*1e3/3.086e22; Om=0.31
def Kz(z,n=1):
    zz=np.linspace(0,z,20001); f=(1+zz)**n/np.sqrt(Om*(1+zz)**3+1-Om); return np.trapezoid(f,zz)
EP=1.22e19
for E,z,name in [(31,0.903,'GRB 090510 (Fermi-LAT, 31 GeV)'),(95,0.34,'GRB 130427A (95 GeV)')]:
    dt=E/EP*Kz(z)/H0; print(f"(3) {name}: delay if E_QG=E_P: {dt:.2f} s")
print("    GRB 090510: photon arrived within <~0.86 s of the burst onset -> E_QG > ~1.2 E_P (linear, subluminal)")
# (4) water analogy: dispersion from molecular grain
for lam in [400e-9,700e-9]:
    n=1.3199+6878e-18/lam**2-1.132e9*0  # rough Cauchy for water
    print(f"(4) water n({lam*1e9:.0f} nm) ~ {n:.4f}")
