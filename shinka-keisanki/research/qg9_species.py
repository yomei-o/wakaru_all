# 種の上限：自由場 1 種あたりのもつれのエントロピーは面積則 S = κ (R/a)²（Srednicki 1993、κ ≈ 0.30）
# 3 次元の自由なスカラー場を球面調和で分け、各 l の動径方向の鎖（格子間隔 a = 1、N 点）で球 j ≤ n の内外のもつれを計算する
import numpy as np, sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 60
def S_l(l,n):
    j=np.arange(1,N+1,dtype=float); K=np.zeros((N,N))
    for i in range(N):
        jj=i+1; K[i,i]+=l*(l+1)/jj**2
        c=(jj+0.5)**2
        K[i,i]+=c/jj**2
        if i+1<N:
            K[i+1,i+1]+=c/(jj+1)**2; K[i,i+1]-=c/(jj*(jj+1)); K[i+1,i]-=c/(jj*(jj+1))
    w,U=np.linalg.eigh(K); sw=np.sqrt(w)
    X=0.5*(U/sw)@U.T; P=0.5*(U*sw)@U.T
    ev=np.linalg.eigvals(X[:n,:n]@P[:n,:n]).real; nu=np.sqrt(np.clip(ev,0.25,None))
    a=nu+0.5; b=nu-0.5
    return float(np.sum(a*np.log(a)-np.where(b>1e-300,b*np.log(np.where(b>1e-300,b,1)),0)))
print(f"N = {N}")
rows=[]
for n in [5,8,10,12,15,20,25]:
    tot=0.0; l=0; last=[]
    while True:
        s=(2*l+1)*S_l(l,n); tot+=s
        if l>50 and s<1e-10*tot: break
        l+=1
        if l>6000: break
    R=n+0.5; rows.append((R,tot))
    print(f"  n={n:>3}  R={R:5.1f}  S={tot:10.4f}  S/R²={tot/R**2:.4f}  （l を {l} まで）",flush=True)
R=np.array([r[0] for r in rows]); S=np.array([r[1] for r in rows])
A=np.vstack([R**2,R,np.ones_like(R)]).T; k=np.linalg.lstsq(A,S,rcond=None)[0]
print(f"フィット S = κR² + bR + c：κ = {k[0]:.4f}（Srednicki 0.30）、b = {k[1]:.3f}、c = {k[2]:.3f}")
