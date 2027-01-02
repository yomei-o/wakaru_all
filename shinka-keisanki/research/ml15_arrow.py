# 時間の矢は「有限の桁の計算機」から出るか
# 可逆な更新（標準写像、面積を保つ、カオス）で、粗視化したエントロピーの増加と、逆回しの失敗を調べる
import numpy as np
rng=np.random.default_rng(15)
K=1.5; N=200000; TWO=2*np.pi
def fwd(x,p): p=(p+K*np.sin(x))%TWO; x=(x+p)%TWO; return x,p
def bwd(x,p): x=(x-p)%TWO; p=(p-K*np.sin(x))%TWO; return x,p
def Sc(x,p,nb=32):
    H,_,_=np.histogram2d(x,p,bins=nb,range=[[0,TWO],[0,TWO]]); q=H.ravel()/H.sum(); q=q[q>0]; return -np.sum(q*np.log(q))
x0=rng.uniform(0,0.3,N); p0=rng.uniform(0,0.3,N)
print(f"(1) 最初は小さな四角に集めた {N} 粒。粗視化エントロピー（32×32 のます、最大 ln1024 = {np.log(1024):.3f}）")
x,p=x0.copy(),p0.copy(); S=[Sc(x,p)]
for t in range(40): x,p=fwd(x,p); S.append(Sc(x,p))
print("    t = 0,5,10,20,40: "+", ".join(f"{S[i]:.3f}" for i in [0,5,10,20,40]))
print("(2) 40 回進めてから 40 回逆回し。途中で 1 回だけ大きさ ε のずれ（丸め誤差）を入れる。戻ったあとのエントロピーと、元に戻った粒の割合")
for eps in [0,1e-15,1e-12,1e-9,1e-6,1e-3]:
    x,p=x0.copy(),p0.copy()
    for t in range(40): x,p=fwd(x,p)
    x=(x+eps*rng.normal(size=N))%TWO
    for t in range(40): x,p=bwd(x,p)
    d=np.abs(((x-x0)+np.pi)%TWO-np.pi)+np.abs(((p-p0)+np.pi)%TWO-np.pi)
    print(f"    ε = {eps:7.0e}: 戻ったあとの S = {Sc(x,p):.3f}（最初 {S[0]:.3f}）、元の位置（誤差 0.01 以内）に戻った割合 {np.mean(d<0.01):.4f}",flush=True)
print("(3) 逆回しできる最長の歩数 t*（半分の粒が戻る）と、ずれ ε の関係：t* ≈ ln(1/ε)/λ")
# リャプノフ指数
x,p=rng.uniform(0,TWO,2000),rng.uniform(0,TWO,2000); dx,dp=np.ones(2000)*1e-9,np.zeros(2000); lam=0
for t in range(2000):
    c=K*np.cos(x); dp2=dp+c*dx; dx2=dx+dp2; x,p=fwd(x,p); n=np.sqrt(dx2**2+dp2**2); lam+=np.mean(np.log(n/1e-9)); dx,dp=dx2/n*1e-9,dp2/n*1e-9
lam/=2000; print(f"    最大リャプノフ指数 λ = {lam:.3f}/歩")
for eps in [1e-15,1e-12,1e-9,1e-6,1e-3]:
    ok=0
    for T in range(2,200,2):
        x,p=x0[:20000].copy(),p0[:20000].copy()
        for t in range(T): x,p=fwd(x,p)
        x=(x+eps*rng.normal(size=20000))%TWO
        for t in range(T): x,p=bwd(x,p)
        d=np.abs(((x-x0[:20000])+np.pi)%TWO-np.pi)+np.abs(((p-p0[:20000])+np.pi)%TWO-np.pi)
        if np.mean(d<0.01)<0.5: break
        ok=T
    print(f"    ε = {eps:7.0e}: t* = {ok:3d}、ln(0.01/ε)/λ = {np.log(0.01/eps)/lam:6.1f}",flush=True)
print("(4) 64 ビットの浮動小数点（ε = 1e−16）そのもので、ずれを入れずに逆回し")
for T in [20,40,60,80,100]:
    x,p=x0[:20000].copy(),p0[:20000].copy()
    for t in range(T): x,p=fwd(x,p)
    for t in range(T): x,p=bwd(x,p)
    d=np.abs(((x-x0[:20000])+np.pi)%TWO-np.pi)+np.abs(((p-p0[:20000])+np.pi)%TWO-np.pi)
    print(f"    T = {T:3d}: 戻った割合 {np.mean(d<0.01):.4f}",flush=True)
