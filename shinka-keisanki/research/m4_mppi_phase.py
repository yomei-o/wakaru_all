import numpy as np
src=open('m3_mppi.py',encoding='utf-8').read().split('J0=cost')[0]
exec(src)
def run_hist(sig,c,K=64,iters=40,seed=0):
    rng=np.random.default_rng(seed); u=np.zeros(T*m); hist=[]
    for it in range(iters):
        E=rng.standard_normal((K,T*m)); J=cost(u+sig*E)
        lam=c*J.std()+1e-12; w=np.exp(-(J-J.min())/lam); w/=w.sum(); u=u+sig*(w@E); hist.append(cost(u[None])[0])
    return np.array(hist)
cs=[0.1,0.25,0.5,1,2,4]
for s in [0.6,1.6]:
    H={c:np.median([run_hist(s,c,seed=k) for k in range(5)],axis=0) for c in cs}
    print(f"sigma={s}: cost after 1 / 3 / 10 / 40 iterations")
    for c in cs: print(f"   c={c:4}: "+"  ".join(f"{H[c][i]:7.0f}" for i in [0,2,9,39]))
# optimum cost of LQ problem (for reference) by least squares
import numpy.linalg as la
K=1; U=np.zeros((1,T*m)); 
# numerical gradient descent to find min
u=np.zeros(T*m); 
for it in range(3000):
    g=np.zeros(T*m); base=cost(u[None])[0]
    E=np.eye(T*m)*1e-4; g=(cost(u[None]+E)-base)/1e-4; u-=2e-3*g
print("reference optimum cost ~", round(cost(u[None])[0]))
