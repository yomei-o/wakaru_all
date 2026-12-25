import numpy as np
# hbar=1. Two-level atom (energy w0) coupled to a bath of modes; single-excitation sector.
# Kofman-Kurizki: rate with projective measurements every tau
#   R(tau) = 2pi * Int G(w) F_tau(w-w0) dw ,  F_tau(D) = (tau/2pi) sinc^2(D tau/2)
w=np.linspace(-40,60,400001); dw=w[1]-w[0]
def F(D,tau): x=D*tau/2; return tau/(2*np.pi)*np.sinc(x/np.pi)**2
def R_formula(G,w0,tau): return 2*np.pi*np.sum(G*F(w-w0,tau))*dw
# --- (0) tail of the window: sinc^2 vs Cauchy
tau=1.0; D=np.array([10,30,100.]); 
print("(0) window tail F_tau(D)*pi*tau*D^2 (oscillation-averaged ->1):",[round(np.mean([F(d+e,tau)*np.pi*tau*(d+e)**2*... if False else F(d+e,tau)*np.pi*tau*(d+e)**2 for e in np.linspace(0,2*np.pi/tau,200)]),3) for d in D])
# --- (1) Lorentzian bath, atom detuned below the peak
w0=1.0; wp=3.0; gam=0.5; g2=0.02
G=g2/np.pi*gam/((w-wp)**2+gam**2)
GR=2*np.pi*np.interp(w0,w,G)
print(f"(1) Lorentzian bath (peak {wp}, width {gam}), atom at {w0}: golden-rule rate {GR:.4e}")
for tau in [0.05,0.2,0.5,1,2,5,20,100]:
    print(f"    tau={tau:6.2f}: R/R_GR = {R_formula(G,w0,tau)/GR:.3f}")
# --- (2) direct simulation with discretized bath + repeated projective measurement
def simulate(Gfun,w0,tau,nmeas,M=3000,wmin=-15,wmax=25):
    wk=np.linspace(wmin,wmax,M); d=wk[1]-wk[0]; gk=np.sqrt(Gfun(wk)*d)
    H=np.zeros((M+1,M+1)); H[0,0]=w0; H[1:,1:]=np.diag(wk); H[0,1:]=gk; H[1:,0]=gk
    E,V=np.linalg.eigh(H); amp=V[0,:]           # <0|e^{-iHt}|0> = sum |V0n|^2 e^{-iE t}
    c=np.sum(np.abs(amp)**2*np.exp(-1j*E*tau))  # survival amplitude for one interval
    p=np.abs(c)**2                              # survival per interval (projection resets)
    return -np.log(p)/tau
Gf=lambda x: g2/np.pi*gam/((x-wp)**2+gam**2)
print("(2) direct simulation (3000 modes) vs formula:")
for tau in [0.2,1,2,5,10]:
    rs=simulate(Gf,w0,tau,1); rf=R_formula(G,w0,tau)
    print(f"    tau={tau:5.1f}: sim R/R_GR={rs/GR:.3f}   formula {rf/GR:.3f}")
# --- (3) the ES/heat-equation analogy: for intermediate tau, R ≈ G smoothed; sign of (R-R_GR) follows curvature?
# compare Gaussian smoothing of G with sigma ~ 1/tau
for tau in [1,2,5]:
    s=np.sqrt(2)/tau
    Gs=np.sum(G*np.exp(-(w-w0)**2/(2*s*s)))*dw/np.sqrt(2*np.pi)/s
    print(f"(3) tau={tau}: sinc^2-smoothed/G = {R_formula(G,w0,tau)/GR:.3f};  gaussian-smoothed(sigma=√2/tau)/G = {Gs/np.interp(w0,w,G):.3f}")
# --- (4) atom at the peak -> Zeno only
G2=g2/np.pi*gam/((w-w0)**2+gam**2); GR2=2*np.pi*np.interp(w0,w,G2)
print("(4) atom at the peak:", [f"tau={t}: {R_formula(G2,w0,t)/GR2:.3f}" for t in [0.2,1,2,5,20]])
# --- (5) Rabi Zeno
for N in [1,3,10,100]:
    print(f"(5) Rabi pi-pulse watched N={N} times: survival {np.cos(np.pi/(2*N))**(2*N):.4f}")
