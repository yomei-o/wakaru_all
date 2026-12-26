import numpy as np
exec(open('t2_thomson.py').read().split('def cube_vs')[0])
def polish(x,steps=4000,lr=0.01):
    for _ in range(steps):
        P=x/np.linalg.norm(x,axis=1,keepdims=True); d=P[:,None,:]-P[None,:,:]; r=np.linalg.norm(d,axis=-1)+np.eye(len(P))
        F=(d/r[...,None]**3).sum(1); F-= (F*P).sum(1,keepdims=True)*P; x=P+lr*F
    return x/np.linalg.norm(x,axis=1,keepdims=True)
for N in [8,12,20]:
    e,x=es(N,1,seed=0); x=polish(x)
    print(f"N={N}: polished E = {E(x):.6f} (known {known[N]})")
    # Hessian in tangent coordinates (numerical), participation ratio
    n=3*N; h=1e-4; f=lambda v: E((x.ravel()+v).reshape(N,3))
    H=np.zeros((n,n)); f0=f(np.zeros(n)); I=np.eye(n)*h
    for i in range(n):
        for j in range(i,n):
            H[i,j]=H[j,i]=(f(I[i]+I[j])-f(I[i]-I[j])-f(-I[i]+I[j])+f(-I[i]-I[j]))/(4*h*h)
    lam=np.linalg.eigvalsh(H); lam=lam[lam>1e-3*lam.max()]
    print(f"   positive Hessian modes {len(lam)} of {n}; d_eff = {lam.sum()**2/(lam**2).sum():.1f}; K/d_eff = {40/(lam.sum()**2/(lam**2).sum()):.2f}")
    if N==8:
        D=np.linalg.norm(x[:,None]-x[None],axis=-1); dm=np.sort(D,1)[:,1:]
        print("   sorted distances from point 0:",np.round(dm[0],4))
        # check two parallel squares twisted by 45deg: find axis = normal of plane through 4 points
        cnt=np.sum(np.abs(dm-dm[:, :1])<1e-3,1); print("   nearest-neighbour count per point:",cnt)
