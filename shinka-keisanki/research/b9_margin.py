import numpy as np, json, time
g=np.array(json.load(open('p1_zeros.json'))); x0=2*g; N=300
X=x0[N-1]; I=(np.log(X/(4*np.pi))+1)/(4*np.pi*X)
def vel(z):
    D=z[:,None]-z[None,:]; np.fill_diagonal(D,np.inf); return 2*(1/D).sum(1)-4*z*I
rng=np.random.default_rng(0)
z=np.concatenate([x0,-x0]).astype(complex)+1e-9j*rng.standard_normal(2*N)
t=0; tc=np.full(N,np.nan); t0=time.time(); tend=-2.0
while t>tend and time.time()-t0<540:
    D=np.abs(z[:,None]-z[None,:]); np.fill_diagonal(D,np.inf)
    act=np.isnan(tc[:250]); m=D[:250][act].min() if act.any() else 1
    h=-2e-3*min(1,(m/0.5)**2); h=min(h,-1e-8)
    k1=vel(z); z=z+h*vel(z+0.5*h*k1); t+=h
    newly=np.isnan(tc)&(np.abs(z[:N].imag)>0.05); tc[newly]=t
done=~np.isnan(tc[:250])
print(f"reached t={t:.3f} in {time.time()-t0:.0f}s; zeros (of first 250) that left the real axis: {done.sum()}")
idx=np.argsort(tc[:250][done])[::-1][:8]
ks=np.nonzero(done)[0][idx]
for k in ks: print(f"  zero #{k+1} gamma={g[k]:.3f} leaves at t={tc[k]:.4f}; gap to nbr={min(g[k+1]-g[k],g[k]-g[k-1]):.3f}")
json.dump({'g':g[:250].tolist(),'tc':[None if np.isnan(v) else float(v) for v in tc[:250]]},open('b9_margin.json','w'))
# binned envelope
for lo,hi in [(0,60),(60,120),(120,180),(180,250)]:
    sel=[tc[k] for k in range(lo,hi) if not np.isnan(tc[k])]
    print(f"  zeros {lo+1}-{hi} (gamma {g[lo]:.0f}-{g[hi-1]:.0f}): left by t=-2: {len(sel)}, latest(max) t_c = {max(sel) if sel else float('nan'):.4f}")
