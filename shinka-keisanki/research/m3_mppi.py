# MPPI-style update on a linear-quadratic reaching task (u in R^100). Scan noise sigma and temperature c = lambda/std(J).
import numpy as np
T,m=50,2; dt=0.1
A=np.eye(4); A[0,2]=A[1,3]=dt; B=np.zeros((4,2)); B[2,0]=B[3,1]=dt
target=np.array([5.,3.,0,0])
def cost(U):   # U: (K, T*m)
    K=U.shape[0]; x=np.zeros((K,4)); J=np.zeros(K); U=U.reshape(K,T,m)
    for t in range(T):
        x=x@A.T+U[:,t]@B.T; J+=((x-target)**2).sum(1)*(1 if t<T-1 else 20)+0.01*(U[:,t]**2).sum(1)
    return J
def run(sig,c,K=64,iters=40,seed=0):
    rng=np.random.default_rng(seed); u=np.zeros(T*m)
    for it in range(iters):
        E=rng.standard_normal((K,T*m)); J=cost(u+sig*E)
        lam=c*J.std()+1e-12; w=np.exp(-(J-J.min())/lam); w/=w.sum()
        u=u+sig*(w@E)
    return cost(u[None])[0]
J0=cost(np.zeros((1,T*m)))[0]
sigs=[0.3,0.6,1.0,1.6,2.5,4.0]; cs=[0.1,0.25,0.5,1,2,4]
print(f"initial cost {J0:.0f}; final cost after 40 iterations (median of 5 seeds)")
print("sigma\c "+"".join(f"{c:>9}" for c in cs))
best=(1e99,None)
for s in sigs:
    row=[]
    for c in cs:
        v=np.median([run(s,c,seed=k) for k in range(5)]); row.append(v)
        if v<best[0]: best=(v,(s,c))
    print(f"{s:6.1f} "+"".join(f"{v:9.0f}" for v in row),flush=True)
print("best (sigma, c) =",best[1],"cost",round(best[0]))
