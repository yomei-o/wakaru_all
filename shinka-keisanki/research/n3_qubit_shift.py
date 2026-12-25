import numpy as np
tw=2*np.pi*1e6; g=1.6*tw; kD=1/103e-9
Sig=lambda E: g**2/(E+1j*kD/2)
print("readout-induced change of the TLS Lamb shift: delta(gphi) = Re Sigma(Δ + i gphi)")
print(" Δ(MHz)   δ(0) kHz   δ(γφ=0.362) kHz   change kHz   δ(γφ=1.0) kHz")
for d in [-11,-3,-1,-0.5,0.5,1,3,11]:
    D=d*tw; a=Sig(D+1e-3j).real/tw*1e3; b=Sig(D+1j*0.362*tw).real/tw*1e3; c=Sig(D+1j*1.0*tw).real/tw*1e3
    print(f"{d:+6.1f}   {a:+9.1f}   {b:+12.1f}      {b-a:+8.1f}     {c:+9.1f}")
# general sum rule check: Cauchy-Riemann  dΓ/dγφ = -2 dδ/dΔ  and  dδ/dγφ = +(1/2) dΓ/dΔ
D=-11*tw; h=1e-3*tw
dG_dz=(-2*Sig(D+1j*h).imag+2*Sig(D+1j*1e-9).imag)/h; dd_dD=(Sig(D+h+1e-9j).real-Sig(D-h+1e-9j).real)/(2*h)
dd_dz=(Sig(D+1j*h).real-Sig(D+1j*1e-9).real)/h; dG_dD=(-2*Sig(D+h+1e-9j).imag+2*Sig(D-h+1e-9j).imag)/(2*h)
print(f"C-R check at -11 MHz: dΓ/dγφ={dG_dz:.4e} vs -2dδ/dΔ={-2*dd_dD:.4e};  dδ/dγφ={dd_dz:.4e} vs (1/2)dΓ/dΔ={0.5*dG_dD:.4e}")
