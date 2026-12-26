import numpy as np
exec(open('h1_heilbronn.py').read().split('for n in')[0])
def run(n,seed,K=60):
    r=np.random.default_rng(seed); x=r.random((n,2)); sig=0.1; bx=x.copy(); bm=minarea(x)
    for stage,(iters,dec) in enumerate([(3000,0.9985),(4000,0.999)]):
        if stage==1: x=bx.copy(); sig=3e-3
        for it in range(iters):
            E=r.standard_normal((K,n,2)); Y=np.clip(x+sig*E,0,1); J=-minarea(Y)
            w=np.exp(-(J-J.min())/(J.std()+1e-300)); w/=w.sum()
            x=np.clip(x+sig*np.tensordot(w,E,1),0,1); sig*=dec
            m=minarea(x)
            if m>bm: bm,bx=m,x.copy()
    return bm,bx
for n in [7,8]:
    res=[run(n,s) for s in range(16)]; v=np.array([a for a,_ in res])
    i=int(v.argmax())
    print(f"n={n}: best {v.max():.7f} = {v.max()/known[n]:.6f} x known; hits(>0.999) {np.sum(v>0.999*known[n])}/16, (>0.9999) {np.sum(v>0.9999*known[n])}/16")
    print("   points:",np.round(res[i][1][np.lexsort(res[i][1].T)],4).tolist())
