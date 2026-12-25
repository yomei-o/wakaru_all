# Backprop gain through RG from Lambda to mu for an operator of mass dimension D (4D):  dimensionless coupling scales as (mu/Lambda)^(D-4)
# i.e. IR effect of a UV coefficient ~ (mu/Lambda)^(D-4)  (D<4 explode, D=4 marginal, D>4 vanish)
import numpy as np
mP=1.22e19; v=246.0; mp=0.938
L=np.log(mP/v)
print(f"layers (e-folds) from Planck to EW: ln(M_P/v) = {L:.1f}")
for D,name in [(2,'Higgs mass^2 (H^2)'),(3,'fermion mass (psi psi) w/o chiral symmetry'),(4,'gauge/Yukawa coupling'),(5,'Weinberg operator (neutrino mass)'),(6,'baryon-number violating (proton decay)')]:
    print(f"  D={D}: gain (v/M_P)^(D-4) = {np.exp(-(D-4)*L):.1e}   {name}")
# proton lifetime from dim-6 at M_GUT
for M in [1e15,1e16]:
    aG=1/40; tau=M**4/(aG**2*mp**5)        # GeV^-1
    yrs=tau*6.582e-25/3.156e7
    print(f"  proton lifetime with M={M:.0e} GeV: ~{yrs:.1e} yr  (Super-K bound > 2.4e34 yr for p->e+ pi0)")
