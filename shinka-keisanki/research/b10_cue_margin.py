import numpy as np, json, time
d=json.load(open('b9_margin.json')); g=np.array(d['g']); tc=np.array([np.nan if v is None else v for v in d['tc']])
s_hat=4*np.pi/np.log(g/(2*np.pi))         # mean spacing in x units
sel=np.arange(49,250); tau_z=tc[sel]/s_hat[sel]**2
taus=[-0.005,-0.01,-0.02,-0.04,-0.06,-0.08,-0.1,-0.12]
Fz=[np.mean(np.nan_to_num(tau_z,nan=-9)>=t) for t in taus]
print("zeta zeros 50-250: tau range needs >=",(-2/s_hat[sel]**2).max())
# CUE
rng=np.random.default_rng(1); N=100; samples=6
def cue(N):
    Z=(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))/np.sqrt(2); Q,R=np.linalg.qr(Z); Q=Q*(np.diag(R)/abs(np.diag(R)))
    th=np.sort(np.angle(np.linalg.eigvals(Q))); return (th+np.pi)/(2*np.pi)*N   # spacing 1, period N
def vel(z):
    D=z[:,None]-z[None,:]; np.fill_diagonal(D,1.0); C=(np.pi/N)/np.tan(np.pi*D/N); np.fill_diagonal(C,0); return 2*C.sum(1)
allt=[]; t0=time.time()
for s in range(samples):
    z=cue(N).astype(complex)+1e-9j*rng.standard_normal(N); t=0; lt=np.full(N,np.nan)
    while t>-0.125:
        D=np.abs(z[:,None]-z[None,:]); np.fill_diagonal(D,np.inf); act=np.isnan(lt); m=D[act].min() if act.any() else 1
        h=-5e-4*min(1,(m/0.3)**2); h=min(h,-2e-7)
        k1=vel(z); z=z+h*vel(z+0.5*h*k1); t+=h
        nw=np.isnan(lt)&(np.abs(z.imag)>0.0125); lt[nw]=t
    allt+=list(lt); print("sample",s,"done",round(time.time()-t0),flush=True)
allt=np.array(allt); print(f"CUE {samples}x{N} done in {time.time()-t0:.0f}s")
Fc=[np.mean(np.nan_to_num(allt,nan=-9)>=t) for t in taus]
# also Poisson (uncorrelated) for contrast
print(" tau     F_zeta  F_CUE")
for t,a,b in zip(taus,Fz,Fc): print(f"{t:7.3f}  {a:.3f}   {b:.3f}")
json.dump({'taus':taus,'Fz':Fz,'Fc':Fc},open('b10_cue.json','w'))
