import numpy as np, json
g=np.array(json.load(open('p1_zeros.json'))); x0=2*g
def vel(z):
    D=z[:,None]-z[None,:]; np.fill_diagonal(D,np.inf); return 2*(1/D).sum(1)
def run(N,tend=-16,dt=-2e-3):
    rng=np.random.default_rng(0)
    z=np.concatenate([x0[:N],-x0[:N]]).astype(complex)+1e-9j*rng.standard_normal(2*N)
    t=0; out={}; mind={'4&5':(9,0),'2&3':(9,0)}
    while t>tend:
        D=np.abs(z[:,None]-z[None,:]); np.fill_diagonal(D,np.inf); m=D[:8,:8].min()
        h=dt*min(1,(m/0.5)**2); h=min(h,-1e-7)
        k1=vel(z); k2=vel(z+0.5*h*k1); z=z+h*k2; t+=h
        for (i,j,name) in [(3,4,'4&5'),(1,2,'2&3')]:
            d=abs(z[i]-z[j])
            if d<mind[name][0]: mind[name]=(d,t)
            if name not in out and abs(z[i].imag)>0.05: out[name]=(round(t,4),round(z[i].real/2,3))
        if len(out)==2: break
    return out,{k:(round(v[1],4),f"{v[0]:.1e}") for k,v in mind.items()}
for N in [100,300]:
    o,m=run(N); print(N,"leave real axis:",o," closest approach (t,dist):",m,flush=True)
