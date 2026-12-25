# Cauchy natural-gradient ES on 1-D landscape made of Lorentzian wells.
# Exact: J(th,z) = Re F(w), w=th+iz,  F(w) = -sum A_j w_j * i/(w - c_j + i w_j)
# Natural gradient (Fisher = (dth^2+dz^2)/(2z^2)) is conformal => trajectories = gradient lines of Re F = level sets of G = Im F.
# Prediction: G is conserved by the (infinite-N) ES flow; landing point th* solves G(th*,0) = G(th0,z0) on the reached branch.
import numpy as np
rng=np.random.default_rng(0)
A=np.array([1.0,1.0,2.5]); C=np.array([0.0,3.0,7.0]); W=np.array([0.3,0.3,1.0])
def F(w): return -(A*W*1j/(w[...,None]-C+1j*W)).sum(-1)
def dF(w): return (A*W*1j/(w[...,None]-C+1j*W)**2).sum(-1)
def L(x): return -(A*W**2/((x[...,None]-C)**2+W**2)).sum(-1)
def exact(th,z,steps=200000,dt=1e-3):
    w=complex(th,z)
    for _ in range(steps):
        d=dF(np.array(w)); gth=d.real; gz=-d.imag
        z=w.imag; w=w+dt*(-2*z*z*gth) + 1j*dt*(-2*z*z*gz)
        if w.imag<1e-4: break
    return w
def es(th,z,N=400,eta=0.05,T=20000):
    for t in range(T):
        u=np.tan(np.pi*(rng.random(N)-0.5)); y=th+z*u; Ly=L(y); Ly=Ly-Ly.mean()
        gth=(Ly*2*u/(z*(1+u*u))).mean(); gz=(Ly*(u*u-1)/(z*(1+u*u))).mean()
        th-=eta*2*z*z*gth; z*=np.exp(-eta*2*z*gz)
        if z<1e-3: break
    return th,z
print("start (th0,z0) |  G0      | exact flow: landing th*, G(th*,0) | stochastic ES (N=400): landing th (5 runs)")
for th0,z0 in [(0.5,0.5),(0.5,2.0),(0.5,4.0),(1.5,3.0),(-2,5),(4.0,1.0)]:
    G0=F(np.array(complex(th0,z0))).imag
    wf=exact(th0,z0); Gf=F(np.array(complex(wf.real,0))).imag
    runs=[es(th0,z0)[0] for _ in range(5)]
    print(f"({th0:4},{z0:3}) | {G0:+.4f} | th*={wf.real:+.3f}  G={Gf:+.4f} | "+" ".join(f"{r:+.2f}" for r in runs))
print("well centers:",C)
