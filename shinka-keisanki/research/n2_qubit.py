# Qubit near a lossy TLS (Thorbeck et al. 2023 parameters). Continuous readout -> Lorentzian filter of HWHM gamma_phi = Poisson kernel z=gamma_phi.
# Exact: Gamma(z) = -2 Im Sigma(w_q + i z), shift(z) = Re Sigma(w_q + i z), Sigma(E) = g^2/(E - w_D + i k/2)
import numpy as np
tw=2*np.pi*1e6                # rad/s per MHz
g=1.6*tw; kD=1/103e-9         # TLS energy decay rate (1/s)
Sig=lambda E: g**2/(E+1j*kD/2)  # E = qubit-TLS detuning (rad/s), complex
gphi=0.362*tw
print("detuning  Gamma_GR(1/us)  Lamb shift(kHz)  Gamma(gphi)/Gamma_GR  predicted slope 1-(2/G)dδ/dω·γφ   regime")
for dMHz in [-11,-6,-3,-1.5,-0.5,0.5,3,11]:
    D=dMHz*tw
    GR=-2*Sig(D+1e-3j).imag; lamb=Sig(D+1e-3j).real
    Gz=-2*Sig(D+1j*gphi).imag
    h=1e-3*tw; dd=(Sig(D+h+1e-3j).real-Sig(D-h+1e-3j).real)/(2*h)
    lin=1-2*dd*gphi/GR
    print(f"{dMHz:+6.1f} MHz   {GR*1e-6:9.4f}       {lamb/tw*1e3:+9.1f}          {Gz/GR:7.3f}              {lin:7.3f}            {'anti-Zeno' if Gz>GR else 'Zeno'}")
print(f"crossover |Δ| where Zeno<->anti-Zeno: dδ/dω=0 at |Δ| = κ/2 = {kD/2/tw:.3f} MHz")
