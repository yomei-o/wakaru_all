import numpy as np
rng=np.random.default_rng(2)
def phi_star(N,wfn,reps=4000,noise=0.0):
    A=0.0;B=0.0
    for _ in range(reps//1):
        z1=rng.standard_normal(N); f=-z1+noise*rng.standard_normal(N)   # lower f = better; f ∝ -z1 (+ curvature noise)
        zs=(f-f.mean())/f.std(); w=wfn(zs)
        A+=np.sum(w*z1); B+=np.sum(w*w)
    A/=reps; B/=reps; return A*A/(2*B)
bz=lambda b:(lambda z:(lambda e:e/e.sum())(np.exp(-b*z)))
opt=lambda z:-z/len(z)
print("d→∞ exact with finite N:  φ*(Boltzmann b)/N  and ratio to optimal linear weights")
for N in [10,100,1000,10000]:
    reps=max(200,400000//N)
    o=phi_star(N,opt,reps); row=[f"opt {o/N:.3f}"]
    for b in [0.5,1,1.5,2]: p=phi_star(N,bz(b),reps); row.append(f"b={b}: {p/N:.3f} ({p/o:.3f})")
    print(f"N={N:6d}: "+"  ".join(row),flush=True)
print(f"asymptotic theory: b^2 e^(-b^2)/2 : b=0.5 {0.25*np.exp(-0.25)/2:.3f}, b=1 {np.exp(-1)/2:.3f}, b=1.5 {2.25*np.exp(-2.25)/2:.3f}, b=2 {4*np.exp(-4)/2:.3f}; opt 0.5 ; ratio at b=1 -> 1/e={1/np.e:.3f}")
print("with curvature noise ratio 0.76 (the d=4000 run), N=100:")
o=phi_star(100,opt,4000,0.76); p=phi_star(100,bz(1),4000,0.76); print(f"   opt {o/100:.3f}, b=1 {p/100:.3f}, ratio {p/o:.3f}")
