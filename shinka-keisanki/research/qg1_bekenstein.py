# 格子の自由場（調和振動子の鎖）で、カシーニのベッケンシュタイン上限 ΔS ≤ ΔK を確かめ、
# モジュラー・ハミルトニアン K がビソニャーノ–ウィッチマン 2π∫x T00 に近いかを見る（mpmath 高精度）
import numpy as np, mpmath as mp, sys
mp.mp.dps=int(sys.argv[2]) if len(sys.argv)>2 else 200
N=int(sys.argv[1]) if len(sys.argv)>1 else 80
m=mp.mpf('1e-3'); cut=N//2
def chain(pert,bond=None):
    K=mp.matrix(N,N)
    for i in range(N):
        K[i,i]=2+m*m+pert[i]
        if i+1<N: K[i,i+1]=K[i+1,i]=-1
    if bond is not None:   # ばね定数 1 → 1+b_i（i と i+1 の間）
        for i in range(N-1):
            b=bond[i]; K[i,i]+=b; K[i+1,i+1]+=b; K[i,i+1]-=b; K[i+1,i]-=b
    w,V=mp.eigsy(K)
    X=mp.matrix(N,N);P=mp.matrix(N,N)
    for k in range(N):
        s=mp.sqrt(w[k]); v=V[:,k]
        X+=v*v.T*(1/(2*s)); P+=v*v.T*(s/2)
    return X,P
def sub(M):
    n=N-cut; R=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): R[i,j]=M[cut+i,cut+j]
    return R
def edens(X,P):
    e=[0.5*(P[i,i]+m*m*X[i,i]) for i in range(N)]
    for i in range(N-1):
        d=X[i,i]-2*X[i,i+1]+X[i+1,i+1]; e[i]+=d/4; e[i+1]+=d/4
    return e
X0,P0=chain([0]*N); XA,PA=sub(X0),sub(P0)
# XA^{1/2} PA XA^{1/2} は対称：固有値 ν²
Xh=mp.sqrtm(XA); w,U=mp.eigsy(Xh*PA*Xh)
n=N-cut
nu=[mp.sqrt(w[k]) for k in range(n)]
eps=[mp.log((v+mp.mpf(1)/2)/(v-mp.mpf(1)/2)) for v in nu]
S0=sum((v+.5)*mp.log(v+.5)-(v-.5)*mp.log(v-.5) for v in nu)
# 単一モードの検算：X=P=ν なら M=N=ε。一般には M = Xh^{-1} U diag(ε ν) U^T Xh^{-1}、N = Xh U diag(ε/ν) U^T Xh
Xhi=Xh**-1
D1=mp.diag([eps[k]*nu[k] for k in range(n)]); D2=mp.diag([eps[k]/nu[k] for k in range(n)])
M=Xhi*U*D1*U.T*Xhi; Nn=Xh*U*D2*U.T*Xh
def S_of(XA1,PA1):
    Xh1=mp.sqrtm(XA1); w1,_=mp.eigsy(Xh1*PA1*Xh1)
    return sum((mp.sqrt(x)+.5)*mp.log(mp.sqrt(x)+.5)-(mp.sqrt(x)-.5)*mp.log(mp.sqrt(x)-.5) for x in w1)
def tr(A,B): return sum(A[i,j]*B[j,i] for i in range(A.rows) for j in range(A.cols))
e0=edens(X0,P0)
print(f"N={N}  ε の最大 {float(max(eps)):.1f}")
print(f"{'位置':>4} {'幅':>4} {'ΔS':>10} {'ΔK':>10} {'2πΣxΔe':>10} {'ΔS/ΔK':>7} {'ΔK/BW':>7}")
for x0 in [3,6,10,16]:
    if x0+6>=n: continue
    for kind,width,amp in [('質量+',1.5,0.5),('ばね弱',1.5,-0.5),('ばね強',1.5,1.0)]:
        g=[mp.e**(-((i-(cut+x0))/mp.mpf(width))**2) for i in range(N)]
        if kind=='質量+': X1,P1=chain([amp*x for x in g])
        else: X1,P1=chain([0]*N,[amp*x for x in g])
        XA1,PA1=sub(X1),sub(P1)
        dS=S_of(XA1,PA1)-S0
        dK=(tr(M,XA1-XA)+tr(Nn,PA1-PA))/2
        e1=edens(X1,P1); bw=2*mp.pi*sum((i-cut+mp.mpf(1)/2)*(e1[i]-e0[i]) for i in range(cut,N))
        print(f"{x0:>4} {kind:>4} {float(dS):10.5f} {float(dK):10.5f} {float(bw):10.5f} {float(dS/dK):7.3f} {float(dK/bw):7.3f}")
