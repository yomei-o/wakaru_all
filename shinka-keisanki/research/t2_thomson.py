import numpy as np
known={4:3.674234,5:6.474691,6:9.985281,7:14.452977,8:19.675288,9:25.759987,10:32.716950,11:40.596451,12:49.165253,13:58.853231,16:92.911655,20:150.881568,24:223.347074}
def E(P):  # P (...,N,3) -> energy
    P=P/np.linalg.norm(P,axis=-1,keepdims=True)
    D=np.linalg.norm(P[...,:,None,:]-P[...,None,:,:],axis=-1)
    N=P.shape[-2]; iu=np.triu_indices(N,1); return (1/D[...,iu[0],iu[1]]).sum(-1)
def es(N,b,K=40,iters=1500,seed=0):
    r=np.random.default_rng(seed); x=r.standard_normal((N,3)); sig=0.3
    for it in range(iters):
        Eps=r.standard_normal((K,N,3)); J=E(x+sig*Eps)
        w=np.exp(-b*(J-J.min())/(J.std()+1e-300)); w/=w.sum()
        step=np.tensordot(w,Eps,1); x=x+sig*step; x/=np.linalg.norm(x,axis=1,keepdims=True)
        sig*=0.997
    return E(x),x
def cube_vs_antiprism():
    c=np.array([[i,j,k] for i in(-1,1) for j in(-1,1) for k in(-1,1)],float); return E(c)
print(f"cube energy (N=8) = {cube_vs_antiprism():.6f} vs known minimum {known[8]}")
for N in [4,5,6,8,12,16,20,24]:
    res={}
    for b in [1,3,10]:
        vals=[es(N,b,seed=s)[0] for s in range(3)]; res[b]=min(vals)
    print(f"N={N:2d}: known {known[N]:.6f} | best ES  b=1: {res[1]-known[N]:+.1e}  b=3: {res[3]-known[N]:+.1e}  b=10: {res[10]-known[N]:+.1e}  (d={3*N}, b_c={np.sqrt(2*np.log(40)):.2f})",flush=True)
