# 2 次元 CDT（因果的動的三角形分割）を進化で解く
# (a) 連続極限のハミルトニアン H = -(L d²/dL² + 2 d/dL) + Λ L（Ambjørn–Loll 1998）
#     基底：E0 = 2√Λ、集団の分布（左固有関数）∝ L e^{-√Λ L}、⟨L⟩ = 2/√Λ
#     進化：突然変異 = フェラー拡散 dL = 2dt + √(2L) dW（X=2L は 4 次元の BESQ、厳密に引ける）、選択 e^{-τΛL}
# (b) 離散の転送行列 T(l,l') = g^{l+l'} C(l+l'-1, l)（l 本と l' 本の辺の間の帯の数）の最大固有値
import numpy as np, sys
from math import comb, lgamma, log
rng=np.random.default_rng(7)
def evolve(Lam,tau=0.01,N=50000,T=40.0):
    L=rng.exponential(1.0,N); logw=0.0; Es=[]
    steps=int(T/tau)
    for s in range(steps):
        X=2*L; X=tau*rng.noncentral_chisquare(4,X/tau); L=X/2   # 厳密な BESQ(4) の遷移（時間 τ、生成子 2X∂²+4∂ → L∂²+2∂）
        w=np.exp(-tau*Lam*L); m=w.mean(); logw+=np.log(m)
        if s>steps//2: Es.append(-np.log(m)/tau)
        # 選択：重みに比例して N 個を引き直す（系統的再抽出）
        c=np.cumsum(w); c/=c[-1]; u=(rng.random()+np.arange(N))/N; L=L[np.searchsorted(c,u)]
    return np.mean(Es),L
RUN_AB=len(sys.argv)<3
if RUN_AB:
    print("(a) 連続極限：進化の集団")
    print(f"{'Λ':>5} {'E0 進化':>9} {'2√Λ':>8} {'⟨L⟩ 進化':>9} {'2/√Λ':>7} {'分布の形の検査 ⟨L²⟩/⟨L⟩²':>10}")
    for Lam in [0.25,1.0,4.0]:
        E,L=evolve(Lam)
        print(f"{Lam:5g} {E:9.4f} {2*np.sqrt(Lam):8.4f} {L.mean():9.4f} {2/np.sqrt(Lam):7.4f} {np.mean(L**2)/L.mean()**2:10.4f}  （L e^(-cL) なら 1.5）")
    print("(b) 離散の転送行列：g → g_c = 1/2 での振る舞い")
    lmax=int(sys.argv[1]) if len(sys.argv)>1 else 1500
    res=[]
    for eps in [0.04,0.02,0.01,0.005,0.0025]:
        g=0.5-eps; n=lmax
        l=np.arange(1,n+1)
        # 対称化：T を l の重み付きで対称に（固有値は不変）。log で組んで指数を取る
        A=np.zeros((n,n))
        for i in range(1,n+1):
            j=np.arange(1,n+1)
            lc=np.array([lgamma(i+jj)-lgamma(i+1)-lgamma(jj) for jj in j])   # C(i+j-1, i)
            A[i-1]=lc+(i+j)*log(g)
        # T(i,j)=C(i+j-1,i) g^{i+j}；S = D T D^{-1} で D=√(i/j) 型にすると対称：C(i+j-1,i)/C(i+j-1,j) = j/i
        S=np.exp(A+0.5*(np.log(l)[:,None]-np.log(l)[None,:]))
        w,V=np.linalg.eigh(S)
        lam=w[-1]; v=np.abs(V[:,-1])
        # 右固有ベクトル（T の）は D^{-1} v、左は D v。分布 ∝ 左×右 = v²
        p=v**2; p/=p.sum(); meanl=np.sum(l*p)
        res.append((eps,lam,meanl,p[-1]/p.max()))
        print(f"  g=1/2-{eps:<7} λ_max={lam:.6f}  -ln λ_max={-np.log(lam):.5f}  ⟨l⟩={meanl:8.2f}  端の重み {p[-1]/p.max():.1e}")
    e=np.array([r[0] for r in res]); gap=np.array([-np.log(r[1]) for r in res]); ml=np.array([r[2] for r in res])
    print("  指数：-ln λ ∝ ε^a で a =",np.round(np.diff(np.log(gap))/np.diff(np.log(e)),3), " ⟨l⟩ ∝ ε^b で b =",np.round(np.diff(np.log(ml))/np.diff(np.log(e)),3))
print("(c) 祖先をたどる（前向き歩行）：歴史の途中の断面の分布 ∝ ψ_左 ψ_右 = L e^{-2√Λ L}、⟨L⟩ = 1/√Λ")
def forward_walk(Lam,tau=0.01,N=50000,T1=20.0,D=10.0):
    L=rng.exponential(1.0,N); snap=None; ids=None
    for s in range(int((T1+D)/tau)):
        if s==int(T1/tau): snap=L.copy(); ids=np.arange(N)
        X=tau*rng.noncentral_chisquare(4,2*L/tau); L=X/2
        w=np.exp(-tau*Lam*L); c=np.cumsum(w); c/=c[-1]; u=(rng.random()+np.arange(N))/N; k=np.searchsorted(c,u)
        L=L[k]
        if ids is not None: ids=ids[k]
    cnt=np.bincount(ids,minlength=N)
    return np.sum(cnt*snap)/N, np.sum(cnt*snap**2)/N
for Lam in [0.25,1.0,4.0]:
    m1,m2=forward_walk(Lam)
    E0=2*np.sqrt(Lam)
    print(f"  Λ={Lam:<5g} ⟨L⟩_途中={m1:.4f}（1/√Λ={1/np.sqrt(Lam):.4f}）  E0·⟨L⟩_途中={E0*m1:.4f}（連続 2、離散の転送行列 2.006）  ⟨L²⟩/⟨L⟩²={m2/m1**2:.3f}（1.5）")
