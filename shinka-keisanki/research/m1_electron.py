import numpy as np
# ---- constants (PDG-ish) ----
alpha0=1/137.035999; me=0.51099895e-3; mmu=0.1056583755; mtau=1.77686  # GeV pole
mP=1.220890e19; v=246.22
masses={'e':me,'mu':mmu,'tau':mtau,'u':2.16e-3,'d':4.67e-3,'s':0.0934,'c':1.27,'b':4.18,'t':172.7}
# (1) Backprop through Wilsonian RG: sensitivity Delta = dln m_IR / dln p_UV
print("(1) Sensitivity (= backprop gradient) of IR mass to UV parameter, Lambda = M_Planck")
Lam=mP
# electron: dm/dlnmu = -(3 alpha/(2pi)) m  (multiplicative, chiral symmetry)
def run_e(mUV,alpha=alpha0):
    # integrate down from Lam to me in ln mu
    t=np.linspace(np.log(Lam),np.log(me),20001); m=mUV
    for i in range(len(t)-1): m+= -(3*alpha/(2*np.pi))*m*(t[i+1]-t[i])
    return m
mUV=me/ (Lam/me)**(3*alpha0/(2*np.pi))   # choose UV value so IR = me
h=1e-6; dE=(np.log(run_e(mUV*(1+h)))-np.log(run_e(mUV*(1-h))))/(np.log(1+h)-np.log(1-h))
print(f"   electron: m_UV/m_IR = {mUV/run_e(mUV):.3f},  Delta_e = dln m_e/dln m_UV = {dE:.4f}")
# Higgs: m^2_IR = m^2_UV - c Lam^2/(16pi^2)   (quadratic threshold sensitivity), c ~ 6 y_t^2 ~ 6
c=6.0; mH2_IR=125.25**2/2
mH2_UV=mH2_IR + c*Lam**2/(16*np.pi**2)
dH=mH2_UV/mH2_IR
print(f"   Higgs:    m^2_UV/m^2_IR = {mH2_UV/mH2_IR:.2e} -> Delta_H = {dH:.2e}  (exploding gradient = fine tuning)")
# irrelevant op: dim-5 Weinberg operator -> neutrino mass m_nu = v^2/M  (vanishing gradient)
for M in [1e14,1e16,mP]:
    print(f"   dim-5 (neutrino): M={M:.0e} GeV -> m_nu ~ v^2/M = {v**2/M*1e9:.3g} eV")
# (2) anomalous dimension needed: y_f = (mu_IR/Lam)^gamma  (partial compositeness / Nelson-Strassler)
print("\n(2) gamma_f such that y_f = (1 TeV / M_P)^gamma_f ,  y_f = sqrt2 m_f / v")
L=np.log(1e3/mP); gam={}
for k,m in masses.items():
    y=np.sqrt(2)*m/v; gam[k]=np.log(y)/L
    print(f"   {k:4s} y={y:.2e}  gamma={gam[k]:.3f}")
# (3) QED self-energy up to Planck with running alpha (charged SM fermions, 1-loop)
print("\n(3) Electron mass: how much is radiative (QED, running alpha up to M_P)?")
Qs=[(-1,me,1),(-1,mmu,1),(-1,mtau,1),(2/3,2.16e-3,3),(-1/3,4.67e-3,3),(-1/3,0.0934,3),(2/3,1.27,3),(-1/3,4.18,3),(2/3,172.7,3),(1,80.4,'W')]
def b(mu):
    s=0
    for q,m,nc in Qs:
        if mu>m:
            s+= (-7.0 if nc=='W' else (4/3)*nc*q*q)   # W contribution ~ -7 (approx)
    return s
t=np.linspace(np.log(me),np.log(mP),200001); a=alpha0; lnm=0.0
for i in range(len(t)-1):
    mu=np.exp(t[i]); dt=t[i+1]-t[i]
    lnm+= -(3*a/(2*np.pi))*dt
    a+= b(mu)*a*a/(2*np.pi)*dt
print(f"   alpha(M_P) ≈ 1/{1/a:.1f};  m_e(M_P)/m_e(m_e) = {np.exp(lnm):.3f}  -> radiative change only {100*(1-np.exp(lnm)):.0f}% over 51 e-folds")
# (4) numerology / look-elsewhere
x=np.log(mP/me); print(f"\n(4) ln(M_P/m_e) = {x:.4f};  3/(8 alpha) = {3/(8*alpha0):.4f}  (rel diff {abs(x-3/(8*alpha0))/x:.2%})")
rng=np.random.default_rng(0)
# family of 'simple formulas' p/q * alpha^-a * pi^k * 2^j, p,q<=12, a in {0,1/2,1,2}, k,j in -2..2
vals=[]
for p in range(1,13):
    for q in range(1,13):
        for a_ in [0,0.5,1,2]:
            for k in range(-2,3):
                for j in range(-2,3):
                    vals.append(p/q*alpha0**(-a_)*np.pi**k*2.0**j)
vals=np.unique(np.round(np.array(vals),10))
def hits(target,tol): return np.sum(np.abs(vals/target-1)<tol)
print(f"   simple-formula family size = {len(vals)}; formulas within 0.3% of ln(M_P/m_e): {hits(x,0.003)}")
fake=[hits(t_,0.003)>0 for t_ in np.exp(rng.uniform(np.log(10),np.log(100),2000))]
print(f"   chance that a RANDOM number in [10,100] has such a match: {np.mean(fake):.0%}  -> 0.3% coincidences are cheap")
K=(me+mmu+mtau)/(np.sqrt(me)+np.sqrt(mmu)+np.sqrt(mtau))**2
print(f"   Koide ratio (pole masses) = {K:.7f}  vs 2/3 = {2/3:.7f}  (diff {abs(K-2/3):.1e}; tau mass error ±0.00012 GeV)")
# Koide random baseline: random lepton-like masses (log-uniform) -> how often within 1e-5 of 2/3?
Ks=[]
for _ in range(200000):
    m=np.sort(np.exp(rng.uniform(np.log(1e-4),np.log(10),3)))
    Ks.append((m.sum())/(np.sqrt(m).sum())**2)
Ks=np.array(Ks); print(f"   random log-uniform triples: P(|K-2/3|<2e-5) = {np.mean(np.abs(Ks-2/3)<2e-5):.1e}; K range [{Ks.min():.3f},{Ks.max():.3f}]")
# Koide with running masses at common scale (QED 1-loop: m(mu) = M[1 - alpha/pi (1 + 3/4 ln(mu^2/M^2))])
for mu in [mtau, 91.19]:
    mr=[M*(1-alpha0/np.pi*(1+0.75*np.log(mu**2/M**2))) for M in (me,mmu,mtau)]
    Kr=sum(mr)/sum(np.sqrt(mr))**2
    print(f"   Koide with QED running masses at mu={mu}: {Kr:.6f} (diff {Kr-2/3:+.1e})")
