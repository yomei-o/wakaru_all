# 連続極限で残るもの：箱 [0,1]（両端固定）の自由場を N 点の格子にし、N を倍々にする。
# 領域 A = [0, 1/2]。σ = 質量 1 の真空、ρ = 質量に滑らかなこぶを足した真空（こぶは A の中）。
# エントロピー S_A は log N で発散し、相対エントロピー D(ρ_A‖σ_A) = ΔK − ΔS は収束するはず。
import mpmath as mp, sys, time
N=int(sys.argv[1]); mp.mp.dps=int(sys.argv[2]) if len(sys.argv)>2 else 300
lam=mp.mpf(sys.argv[3]) if len(sys.argv)>3 else mp.mpf(200)
a=mp.mpf(1)/(N+1); xs=[(i+1)*a for i in range(N)]; cut=N//2   # A = 最初の cut 点（x < 1/2）
def vac(m2):
    K=mp.matrix(N,N)
    for i in range(N):
        K[i,i]=2/a**2+m2[i]
        if i+1<N: K[i,i+1]=K[i+1,i]=-1/a**2
    w,V=mp.eigsy(K); X=mp.matrix(N,N); P=mp.matrix(N,N)
    for k in range(N):
        s=mp.sqrt(w[k]); v=V[:,k]; X+=v*v.T*(1/(2*s)); P+=v*v.T*(s/2)
    return X,P
def sub(M):
    R=mp.matrix(cut,cut)
    for i in range(cut):
        for j in range(cut): R[i,j]=M[i,j]
    return R
def tr(A,B): return sum(A[i,j]*B[j,i] for i in range(A.rows) for j in range(A.cols))
def sympl(XA,PA):
    Xh=mp.sqrtm(XA); w,U=mp.eigsy(Xh*PA*Xh); return Xh,U,[mp.sqrt(x) for x in w]
def Sof(nu): return sum((v+.5)*mp.log(v+.5)-(v-.5)*mp.log(v-.5) for v in nu)
t0=time.time()
bump=[lam*mp.e**(-((x-mp.mpf('0.3'))/mp.mpf('0.06'))**2) for x in xs]
X0,P0=vac([1]*N); X1,P1=vac([1+b for b in bump])
XA,PA=sub(X0),sub(P0); XB,PB=sub(X1),sub(P1)
Xh,U,nu=sympl(XA,PA); S0=Sof(nu)
eps=[mp.log((v+.5)/(v-.5)) for v in nu]
Xhi=Xh**-1
M=Xhi*U*mp.diag([eps[k]*nu[k] for k in range(cut)])*U.T*Xhi
Nn=Xh*U*mp.diag([eps[k]/nu[k] for k in range(cut)])*U.T*Xh
_,_,nu1=sympl(XB,PB); S1=Sof(nu1)
dK=(tr(M,XB-XA)+tr(Nn,PB-PA))/2; dS=S1-S0
print(f"N={N:4d}  S_A(σ)={float(S0):.5f}  S_A(ρ)={float(S1):.5f}  ΔS={float(dS):.6f}  ΔK={float(dK):.6f}  D={float(dK-dS):.6f}  min(ν-½)={float(min(nu)-mp.mpf(1)/2):.1e}  {time.time()-t0:.0f}s",flush=True)
