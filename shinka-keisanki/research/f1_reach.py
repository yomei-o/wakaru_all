# How many RG layers (e-folds above v) can an IR measurement reach?  coefficient ~ (v/Λ)^(D-4)  -> n = ln(Λ/v) = ln(1/ε)/(D-4)
import numpy as np
v=246.0; NL=np.log(1.22e19/v)
print(f"total layers ln(M_P/v) = {NL:.1f}")
rows=[]
# Fermi theory: G_F from muon decay -> scale of the next layer
GF=1.1663787e-5; print(f"Fermi: 1/sqrt(sqrt2 G_F) = {1/np.sqrt(np.sqrt(2)*GF):.1f} GeV ; M_W = g v/2 ~ 0.65*246/2 = {0.65*246/2:.0f} GeV (found 80.4)")
# LEP-type precision 1e-3 on D=6
for name,eps,D in [('LEP electroweak precision (1e-3)',1e-3,6),('LHC Higgs couplings (~5%)',0.05,6)]:
    L=v*eps**(-1/(D-4)); rows.append((name,L))
# neutrino mass (D=5): m = v^2/Λ
mnu=0.05e-9; L=v**2/mnu; rows.append(('neutrino mass 0.05 eV (D=5)',L))
# proton lifetime (D=6): tau ~ Λ^4/(α^2 m_p^5)
tau=2.4e34*3.156e7/6.582e-25; L=(tau*(1/40)**2*0.938**5)**0.25; rows.append(('proton lifetime > 2.4e34 yr (D=6)',L))
# kaon mixing, generic flavour-violating D=6 (standard estimate)
rows.append(('K-Kbar mixing (eps_K), generic coeff. (D=6, std. estimate)',1e8))
for name,L in rows:
    n=np.log(L/v); print(f"{name:58s}: Λ ~ {L:.2e} GeV  -> {n:5.1f} layers of {NL:.1f}  (equivalent precision on D=6: {np.exp(-2*n):.0e})")
