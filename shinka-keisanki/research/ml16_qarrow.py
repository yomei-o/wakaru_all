# 量子版の時間の矢：ħ は宇宙の計算機の「桁」か
# 量子キックトップ（スピン j、ħ_eff = 1/j）。U = exp(−i k Jz²/(2j+1)) exp(−i (π/2) Jy)、k = 6（カオス）
import numpy as np
def spin(j):
    m=np.arange(j,-j-1,-1.0); d=len(m)
    Jz=np.diag(m); jp=np.zeros((d,d))
    for i in range(1,d): jp[i-1,i]=np.sqrt(j*(j+1)-m[i]*(m[i]+1))
    Jy=(jp-jp.T)/(2j); return Jz,Jy
def U_of(j,k=6.0):
    Jz,Jy=spin(j); w,V=np.linalg.eigh(Jy)
    Ry=V@np.diag(np.exp(-1j*np.pi/2*w))@V.conj().T
    return np.diag(np.exp(-1j*k*np.diag(Jz)**2/(2*j+1)))@Ry, Jz, Jy
def coherent(j,th,ph):
    Jz,Jy=spin(j); d=2*j+1; m=np.arange(j,-j-1,-1.0)
    from math import lgamma
    lc=np.array([0.5*(lgamma(2*j+1)-lgamma(j+mm+1)-lgamma(j-mm+1)) for mm in m])
    a=np.exp(lc+(j+m)*np.log(np.cos(th/2)+1e-300)+(j-m)*np.log(np.sin(th/2)+1e-300)+1j*(j-m)*ph)
    return a/np.linalg.norm(a)
print("(1) 状態を ε だけずらして、進めて戻す：重なり |⟨ψ|ψ′⟩|² は時間によらず一定（ユニタリはずれを育てない）")
j=50; U,Jz,Jy=U_of(j); psi=coherent(j,1.0,1.0)
rng=np.random.default_rng(16)
for eps in [1e-6,1e-3]:
    n=rng.normal(size=psi.shape)+1j*rng.normal(size=psi.shape); p2=psi+eps*n/np.linalg.norm(n); p2/=np.linalg.norm(p2)
    f0=abs(np.vdot(psi,p2))**2; a,b=psi.copy(),p2.copy()
    for t in range(40): a=U@a; b=U@b
    print(f"    ε = {eps:.0e}: 最初の重なり {f0:.12f}、40 歩後 {abs(np.vdot(a,b))**2:.12f}")
print("(2) 時間外順序相関 C(t) = ⟨|[Jz(t), Jz]|²⟩/j⁴ が育つ速さと、飽和する時刻（エーレンフェスト時間）t_E")
res=[]
for j in [16,32,64,128,256,512,1024]:
    U,Jz,Jy=U_of(j); psi=coherent(j,1.0,1.0); V=Jz/j
    W=V.copy(); C=[]
    Ud=U.conj().T
    for t in range(30):
        comm=W@V-V@W; C.append(np.real(np.vdot(comm@psi,comm@psi)))
        W=Ud@W@U
    C=np.array(C)
    i=next((t for t in range(1,30) if C[t]>0.05),None)
    tE=(i-1)+(np.log(0.05)-np.log(C[i-1]))/(np.log(C[i])-np.log(C[i-1])) if i else np.nan   # 対数で内挿
    g=np.log(C[2]/C[1])/2   # 初期の伸び：C ∝ e^(2λt)
    res.append((j,tE)); print(f"    j = {j:3d}（ħ_eff = 1/{j}）: C(1..6) = "+", ".join(f"{x:.1e}" for x in C[1:7])+f"、t_E = {tE:.2f}、初期の伸び率 λ = {g:.2f}",flush=True)
res=np.array(res,float); sl=np.polyfit(np.log(res[:,0]),res[:,1],1)[0]
print(f"    t_E の ln j に対する傾き = {sl:.3f} 歩 → 実効の伸び率 λ = 1/傾き = {1/sl:.3f}（C ∝ e^(2λt)/j² なら t_E = (ln j)/λ ＋ 一定）")
print("(3) 古典のキックトップのリャプノフ指数（同じ k = 6）")
def cmap(X,k=6.0):
    x,y,z=X
    x,z=z,-x  # y 軸まわり π/2 回転
    a=k*z; x,y=x*np.cos(a)-y*np.sin(a), x*np.sin(a)+y*np.cos(a)
    return np.array([x,y,z])
th,ph=1.0,1.0; X=np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
Y=X+1e-9*np.array([0.3,-0.2,0.1]); Y/=np.linalg.norm(Y); lam=0
for t in range(3000):
    X=cmap(X); Y=cmap(Y); d=np.linalg.norm(Y-X); lam+=np.log(d/1e-9); Y=X+(Y-X)/d*1e-9; Y/=np.linalg.norm(Y)
print(f"    古典の λ = {lam/3000:.3f}/歩（同じ点から）")
print("(4) 古典で同じ量を：点の周りの小さな雲（幅 1/√j）で ∂z(t)/∂(最初の位置) の 2 乗平均の伸び（有限時間の伸び率）")
rng=np.random.default_rng(3)
X0=np.array([np.sin(1.0)*np.cos(1.0),np.sin(1.0)*np.sin(1.0),np.cos(1.0)])
def zt(X,t):
    for s in range(t): X=cmap(X)
    return X[2]
for t in [1,2,3,4,5]:
    g=[]
    for trial in range(300):
        X=X0+rng.normal(size=3)*0.03; X/=np.linalg.norm(X)
        # 球面上の接ベクトルに沿った微分
        e=np.cross(X,[0,0,1.0]); e/=np.linalg.norm(e)
        h=1e-7; Xp=X+h*e; Xp/=np.linalg.norm(Xp); g.append(((zt(Xp,t)-zt(X,t))/h)**2)
    print(f"    t = {t}: ⟨(∂z(t)/∂φ0)²⟩ = {np.mean(g):.3e}" + (f"、1 歩あたりの伸び率 λ = {0.5*np.log(np.mean(g)/prev)/1:.2f}" if t>1 else ""))
    prev=np.mean(g)
