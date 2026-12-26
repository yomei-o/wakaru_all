import mpmath as mp, numpy as np
exec(open('b2_dbn_mp.py').read().split('t0=time.time()')[0])
def nz(t,a,b,m=241):
    G=np.linspace(a,b,m); v=[H(t,2*g) for g in G]
    idx=[i for i in range(m-1) if mp.sign(v[i])!=mp.sign(v[i+1])]
    return len(idx),[float(G[i]) for i in idx]
for (lo,hi,a,b,name) in [(-4.0,-3.5,30,36,'zeros 4&5 (30.42, 32.94)'),(-13.0,-10.0,20,31,'zeros 2&3 (21.02, 25.01)')]:
    for _ in range(12):
        mid=(lo+hi)/2; k,_z=nz(mid,a,b)
        if k>=2: hi=mid
        else: lo=mid
    k,z=nz(hi,a,b,481)
    print(f"{name}: collide at t = {(lo+hi)/2:.4f} (+-{(hi-lo)/2:.4f}), just before: {np.round(z,3).tolist()}",flush=True)
