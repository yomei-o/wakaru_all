# Can Zeno/anti-Zeno (Kofman-Kurizki) explain the neutron lifetime bottle-beam discrepancy?
# Final-state density G(W) for beta decay at total energy release W (MeV): f(W) = ∫_{me}^{W} p E (W-E)^2 F(E) dE  (Fermi function ~1 for Z=1, ignore recoil)
import numpy as np
me=0.51099895; W0=me+0.78233   # total electron energy endpoint (MeV)
def f(W):
    if W<=me: return 0.0
    E=np.linspace(me,W,4001); p=np.sqrt(np.clip(E*E-me*me,0,None))
    return np.trapezoid(p*E*(W-E)**2,E)
Ws=np.linspace(me-2,me+12,28001); dW=Ws[1]-Ws[0]
G=np.array([f(w) for w in Ws])
G0=f(W0)
m=np.abs(Ws-W0)>dW/2
half=np.sum((G0-G[m])/(Ws[m]-W0)**2)*dW/np.pi     # (-Δ)^{1/2} G at W0  [1/MeV]*G
C=-half/G0                                         # R/R_GR ≈ 1 + C/τ (τ in 1/MeV)
hbar=6.582119569e-22  # MeV s
print(f"G grows like W^n near endpoint: dlnG/dlnW = {(np.log(f(W0*1.001))-np.log(f(W0*0.999)))/(np.log(1.001)-np.log(0.999)):.2f}")
print(f"C = {C:+.3f} /MeV  -> sign: {'anti-Zeno (watching speeds decay)' if C>0 else 'Zeno'}")
print("caveat: G truncated at W<=me+12 MeV (G grows ~W^5 beyond); C depends on the UV cutoff of the continuum")
for cut in [3,6,12]:
    mm=m&(Ws<=me+cut); h=np.sum((G0-G[mm])/(Ws[mm]-W0)**2)*dW/np.pi - G0*(1/(np.pi*(me+cut-W0)))  # crude: remove contribution beyond cut treated as G=0
    print(f"   cutoff {cut} MeV above me: C ≈ {-h/G0:+.2f} /MeV")
for tau in [1e-9,1e-15,1e-20]:
    print(f"measurement interval {tau:.0e} s: relative rate change C*hbar/tau = {C*hbar/tau:.1e}")
need=C*hbar/0.0105
print(f"to get the 1.05% bottle-beam difference, the neutron must be 'watched' every {need:.1e} s")
print("bottle: wall collision every ~0.01-0.1 s ; beam: flight ~ms. -> Zeno corrections ~1e-19 or smaller")
