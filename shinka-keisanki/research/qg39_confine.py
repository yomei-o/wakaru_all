# 換算表が「掛ける順番で結果が変わる」（非可換）とき、閉じ込めは起きるか
# 4 次元格子 L⁴ のゲージ理論のモンテカルロ（メトロポリス、市松模様で一斉更新）。U(1)（電磁気）と SU(2)
# ウィルソンループ W(R,T) とクロイツ比 χ(2,2) = −ln[W(2,2)W(1,1)/W(1,2)²]（弦の張力の目安）
import numpy as np, sys
L=int(sys.argv[1]) if len(sys.argv)>1 else 6
rng=np.random.default_rng(5)
co=np.indices((L,)*4).sum(0)%2
def sh(a,mu,s):  # a(x + s·μ̂)
    return np.roll(a,-s,axis=mu)
# ---------- U(1)：角度 ----------
def u1_run(beta,nth=150,nme=150,eps=1.0):
    th=np.zeros((4,L,L,L,L))
    def staple(mu):
        A=np.zeros((L,)*4,complex)
        for nu in range(4):
            if nu==mu: continue
            A+=np.exp(1j*(sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu]))
            A+=np.exp(1j*(-sh(sh(th[nu],mu,1),nu,-1)-sh(th[mu],nu,-1)+sh(th[nu],nu,-1)))
        return A
    out=[]
    for sw in range(nth+nme):
        for mu in range(4):
            for p in (0,1):
                A=staple(mu); m=(co==p)
                for hit in range(3):
                    new=th[mu]+rng.uniform(-eps,eps,th[mu].shape)
                    dS=-beta*(np.real(np.exp(1j*new)*A)-np.real(np.exp(1j*th[mu])*A))
                    acc=m&(rng.random(dS.shape)<np.exp(-np.clip(dS,-50,50)))
                    th[mu]=np.where(acc,new,th[mu])
        if sw>=nth: out.append(u1_loops(th))
    return np.array(out).mean(0)
def u1_loops(th):
    res=[]
    for (R,T) in [(1,1),(1,2),(2,2)]:
        acc=0;n=0
        for mu in range(4):
            for nu in range(4):
                if mu==nu: continue
                ph=np.zeros((L,)*4)
                for i in range(R): ph+=sh(th[mu],mu,i)
                for j in range(T): ph+=sh(sh(th[nu],mu,R),nu,j)
                for i in range(R): ph-=sh(sh(th[mu],nu,T),mu,i)
                for j in range(T): ph-=sh(th[nu],nu,j)
                acc+=np.cos(ph).mean(); n+=1
        res.append(acc/n)
    return res
# ---------- SU(2)：単位四元数 ----------
def qm(a,b):
    a0,a1,a2,a3=a[...,0],a[...,1],a[...,2],a[...,3]; b0,b1,b2,b3=b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def qc(a): return a*np.array([1,-1,-1,-1])
def shq(a,mu,s): return np.roll(a,-s,axis=mu)
def su2_run(beta,nth=150,nme=150,eps=0.6):
    U=np.zeros((4,L,L,L,L,4)); U[...,0]=1
    def staple(mu):
        A=np.zeros((L,)*4+(4,))
        for nu in range(4):
            if nu==mu: continue
            A+=qm(qm(shq(U[nu],mu,1),qc(shq(U[mu],nu,1))),qc(U[nu]))
            A+=qm(qm(qc(shq(shq(U[nu],mu,1),nu,-1)),qc(shq(U[mu],nu,-1))),shq(U[nu],nu,-1))
        return A
    out=[]
    for sw in range(nth+nme):
        for mu in range(4):
            for p in (0,1):
                A=staple(mu); m=(co==p)
                for hit in range(3):
                    v=rng.normal(size=U[mu].shape)*np.array([0,1,1,1])*eps; v[...,0]=1; v/=np.linalg.norm(v,axis=-1,keepdims=True)
                    new=qm(v,U[mu])
                    dS=-beta*(qm(new,A)[...,0]-qm(U[mu],A)[...,0])   # (1/2) Re Tr = 四元数の実部
                    acc=m&(rng.random(dS.shape)<np.exp(-np.clip(dS,-50,50)))
                    U[mu]=np.where(acc[...,None],new,U[mu])
        if sw%10==0 and sw>0: U[mu]/=np.linalg.norm(U[mu],axis=-1,keepdims=True)
        if sw>=nth: out.append(su2_loops(U))
    return np.array(out).mean(0)
def su2_loops(U):
    res=[]
    for (R,T) in [(1,1),(1,2),(2,2)]:
        acc=0;n=0
        for mu in range(4):
            for nu in range(4):
                if mu==nu: continue
                P=np.zeros((L,)*4+(4,)); P[...,0]=1
                for i in range(R): P=qm(P,shq(U[mu],mu,i))
                for j in range(T): P=qm(P,shq(shq(U[nu],mu,R),nu,j))
                for i in reversed(range(R)): P=qm(P,qc(shq(shq(U[mu],nu,T),mu,i)))
                for j in reversed(range(T)): P=qm(P,qc(shq(U[nu],nu,j)))
                acc+=P[...,0].mean(); n+=1
        res.append(acc/n)
    return res
def chi(w): return -np.log(w[2]*w[0]/w[1]**2)
which=sys.argv[2] if len(sys.argv)>2 else "both"
if which in ("u1","both"):
    print(f"U(1)（電磁気）、{L}⁴ 格子",flush=True)
    for b in [0.7,0.9,1.0,1.1,1.3,1.6]:
        w=u1_run(b); print(f"  β = {b}: W(1,1) = {w[0]:.4f}, W(1,2) = {w[1]:.4f}, W(2,2) = {w[2]:.5f}, χ(2,2) = {chi(w):.3f}",flush=True)
if which in ("su2","both"):
    print(f"SU(2)（非可換）、{L}⁴ 格子",flush=True)
    for b in [1.5,1.9,2.2,2.5,2.8]:
        w=su2_run(b); print(f"  β = {b}: W(1,1) = {w[0]:.4f}, W(1,2) = {w[1]:.4f}, W(2,2) = {w[2]:.5f}, χ(2,2) = {chi(w):.3f}",flush=True)

# ---------- 静的なポテンシャル V(R) = ln[W(R,T)/W(R,T+1)] ----------
def loops_gen(get, Rmax=4, Tmax=4):
    W=np.zeros((Rmax+1,Tmax+1))
    for R in range(1,Rmax+1):
        for T in range(1,Tmax+1):
            W[R,T]=get(R,T)
    return W
if which in ("pot_u1","pot_su2"):
    beta=float(sys.argv[3]); nme=int(sys.argv[4]) if len(sys.argv)>4 else 200
    if which=="pot_u1":
        th=np.zeros((4,L,L,L,L))
        def staple(mu):
            A=np.zeros((L,)*4,complex)
            for nu in range(4):
                if nu==mu: continue
                A+=np.exp(1j*(sh(th[nu],mu,1)-sh(th[mu],nu,1)-th[nu]))
                A+=np.exp(1j*(-sh(sh(th[nu],mu,1),nu,-1)-sh(th[mu],nu,-1)+sh(th[nu],nu,-1)))
            return A
        def upd():
            for mu in range(4):
                for p in (0,1):
                    A=staple(mu); m=(co==p)
                    for hit in range(3):
                        new=th[mu]+rng.uniform(-1,1,th[mu].shape)
                        dS=-beta*(np.real(np.exp(1j*new)*A)-np.real(np.exp(1j*th[mu])*A))
                        acc=m&(rng.random(dS.shape)<np.exp(-np.clip(dS,-50,50))); th[mu]=np.where(acc,new,th[mu])
        def get(R,T):
            acc=0;n=0
            for mu in range(4):
                for nu in range(4):
                    if mu==nu: continue
                    ph=np.zeros((L,)*4)
                    for i in range(R): ph+=sh(th[mu],mu,i)
                    for j in range(T): ph+=sh(sh(th[nu],mu,R),nu,j)
                    for i in range(R): ph-=sh(sh(th[mu],nu,T),mu,i)
                    for j in range(T): ph-=sh(th[nu],nu,j)
                    acc+=np.cos(ph).mean(); n+=1
            return acc/n
    else:
        U=np.zeros((4,L,L,L,L,4)); U[...,0]=1
        def staple(mu):
            A=np.zeros((L,)*4+(4,))
            for nu in range(4):
                if nu==mu: continue
                A+=qm(qm(shq(U[nu],mu,1),qc(shq(U[mu],nu,1))),qc(U[nu]))
                A+=qm(qm(qc(shq(shq(U[nu],mu,1),nu,-1)),qc(shq(U[mu],nu,-1))),shq(U[nu],nu,-1))
            return A
        def upd():
            for mu in range(4):
                for p in (0,1):
                    A=staple(mu); m=(co==p)
                    for hit in range(3):
                        v=rng.normal(size=U[mu].shape)*np.array([0,1,1,1])*0.6; v[...,0]=1; v/=np.linalg.norm(v,axis=-1,keepdims=True)
                        new=qm(v,U[mu]); dS=-beta*(qm(new,A)[...,0]-qm(U[mu],A)[...,0])
                        acc=m&(rng.random(dS.shape)<np.exp(-np.clip(dS,-50,50))); U[mu]=np.where(acc[...,None],new,U[mu])
                U[mu]/=np.linalg.norm(U[mu],axis=-1,keepdims=True)
        def get(R,T):
            acc=0;n=0
            for mu in range(4):
                for nu in range(4):
                    if mu==nu: continue
                    P=np.zeros((L,)*4+(4,)); P[...,0]=1
                    for i in range(R): P=qm(P,shq(U[mu],mu,i))
                    for j in range(T): P=qm(P,shq(shq(U[nu],mu,R),nu,j))
                    for i in reversed(range(R)): P=qm(P,qc(shq(shq(U[mu],nu,T),mu,i)))
                    for j in reversed(range(T)): P=qm(P,qc(shq(U[nu],nu,j)))
                    acc+=P[...,0].mean(); n+=1
            return acc/n
    for s in range(200): upd()
    Ws=[]
    for s in range(nme):
        upd(); upd()
        Ws.append(loops_gen(get))
    Ws=np.array(Ws); Wm=Ws.mean(0); nb=10; blk=Ws.reshape(nb,-1,5,5).mean(1)
    print(f"{which} β = {beta}, {L}⁴, 測定 {nme} 回")
    Rs=np.arange(1,5); V=np.log(Wm[1:,3]/Wm[1:,4]); Vb=np.log(blk[:,1:,3]/blk[:,1:,4]); dV=Vb.std(0)/np.sqrt(nb-1)
    for R in Rs: print(f"  R = {R}: V = {V[R-1]:.4f} ± {dV[R-1]:.4f}")
    Afit=np.c_[np.ones(4),Rs,-1/Rs]; c,sig,e=np.linalg.lstsq(Afit,V,rcond=None)[0]
    sigs=[np.linalg.lstsq(Afit,vb,rcond=None)[0][1] for vb in Vb]
    print(f"  V = c + σR − e/R の当てはめ：σ = {sig:.4f} ± {np.std(sigs)/np.sqrt(nb-1):.4f}, e = {e:.3f}, c = {c:.3f}")
