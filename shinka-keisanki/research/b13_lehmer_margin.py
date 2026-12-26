import numpy as np, json
d=json.load(open('b12_lehmer.json')); g=np.array(d['g']); k0=d['k0']; x=2*g
i=6709-k0; a,b=i,i+1; zm=(x[a]+x[b])/2; D=x[b]-x[a]
rho=lambda X: np.log(X/(4*np.pi))/(4*np.pi)
def integ(f,lo,hi,n=200001):
    X=np.geomspace(lo,hi,n); return np.trapezoid(f(X),X)
others=np.delete(x,[a,b])
S_near=np.sum(1/(zm-others)**2)
lo,hi=x[0]-0.5*(x[1]-x[0]), x[-1]+0.5*(x[-1]-x[-2])
S_far=integ(lambda X: rho(X)/(zm-X)**2, 20, lo)+integ(lambda X: rho(X)/(zm-X)**2, hi, 1e9)+integ(lambda X: rho(X)/(zm+X)**2, 20, 1e9)
S=S_near+S_far
tc=np.log(1-S*D*D/2)/(4*S)
print(f"Lehmer pair gamma {g[a]:.6f}, {g[b]:.6f}; gap {g[b]-g[a]:.6f} (x-gap {D:.6f})")
print(f"S_near={S_near:.4f}  S_far={S_far:.4f}  S*D^2/2={S*D*D/2:.2e}")
print(f"isolated -D^2/8 = {-D*D/8:.4e};  formula t_c = {tc:.4e}")
# local ODE check: pair + neighbours (282 zeros) + linear far-field
z=x.astype(complex)+1e-12j*np.random.default_rng(0).standard_normal(len(x)); t=0
Sfar_lin=S_far
while True:
    gap=abs(z[b]-z[a]); h=-min(1e-6, 0.02*gap*gap)
    Dm=z[:,None]-z[None,:]; np.fill_diagonal(Dm,np.inf); v=2*(1/Dm).sum(1)
    v=v-2*Sfar_lin*(z-zm)   # far-field linearised compression (2*S_far*Delta/2 each side)
    z=z+h*v; t+=h
    if abs(z[a].imag)>1e-3 or gap<1e-5: break
print(f"local ODE (282 zeros + far field): t_c = {t:.4e}")
