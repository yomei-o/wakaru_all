# 量子への拡張の数値検査
import numpy as np
rng=np.random.default_rng(1)
def herm(d):
    A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); return (A+A.conj().T)/2
def fn(M,f):
    w,V=np.linalg.eigh(M); return (V*f(w))@V.conj().T
def relent(r,s):
    return np.real(np.trace(r@(fn(r,lambda w:np.log(np.maximum(w,1e-300)))-fn(s,np.log))))
def sigma_eff(rho,H):
    # 最小の σ：すべての λ で log tr(ρ e^{λ(H-<H>)}) ≤ λ²σ²/2
    m=np.real(np.trace(rho@H)); best=0
    for l in np.concatenate([np.linspace(-20,-1e-3,800),np.linspace(1e-3,20,800)]):
        c=np.log(np.real(np.trace(rho@fn(H-m*np.eye(len(H)),lambda w:np.exp(l*w)))))
        best=max(best,2*c/l**2)
    return np.sqrt(best)
print("(a) 支配された選択 ρ_Q ≤ K ρ_P：量子版の速度制限")
worst=0
for trial in range(300):
    d=rng.integers(2,7); H=herm(d); beta=rng.uniform(0.1,3)
    rp=fn(H,lambda w:np.exp(-beta*w)); rp/=np.trace(rp).real
    K=rng.uniform(1.2,20)
    # A: 0 ≤ A ≤ K I をランダムに → ρ_Q = √ρ A √ρ / tr
    w,V=np.linalg.eigh(herm(d)); A=(V*rng.uniform(0,1,d))@V.conj().T
    s=fn(rp,np.sqrt); rq=s@A@s; t=np.trace(rq).real; A=A/t
    if np.linalg.eigvalsh(A).max()>K: A=A*(1);  # 必要なら K を調整
    K=max(K,np.linalg.eigvalsh(A).max()); rq=rq/t
    D=relent(rq,rp); sg=sigma_eff(rp,H)
    gain=np.real(np.trace(rq@H)-np.trace(rp@H))
    worst=max(worst,abs(gain)/(sg*np.sqrt(2*D)))
    assert D<=np.log(K)+1e-9
print("  max |ΔE|/(σ√(2D)) =",round(worst,4),"(≤1 なら成立)  D ≤ log K：全例成立")
print("(b) 後選択（測定の反作用）：qubit H=σz、熱平衡、σx を測って + を残す（p=1/2）")
sz=np.diag([1.,-1.]); plus=np.array([[.5,.5],[.5,.5]])
for beta in [0.5,1,2,4]:
    rp=fn(sz,lambda w:np.exp(-beta*w)); rp/=np.trace(rp).real
    rq=plus  # P+ ρ P+ / p = |+><+|
    p=np.real(np.trace(plus@rp)); gain=np.real(np.trace(rq@sz)-np.trace(rp@sz))
    sg=sigma_eff(rp,sz); bound=sg*np.sqrt(2*np.log(1/p))
    Dmax=np.log(np.linalg.eigvalsh(fn(rp,lambda w:w**-0.5)@rq@fn(rp,lambda w:w**-0.5)).max())
    print(f"  β={beta}: 得たエネルギー {gain:.4f}  古典の上限 σ√(2ln(1/p)) {bound:.4f}  D_max(ρQ‖ρP)={Dmax:.3f} vs ln(1/p)={np.log(1/p):.3f}")
print("(c) 量子回路での ES：f(θ)=<ψ(θ)|H|ψ(θ)>、2 qubit、パラメータ 4 個")
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=sz;I2=np.eye(2)
def rot(P,th): return np.cos(th/2)*np.eye(len(P))-1j*np.sin(th/2)*P
CZ=np.diag([1,1,1,-1])
Hc=np.kron(Z,Z)+0.7*np.kron(X,I2)+0.3*np.kron(I2,Y)
def f(t):
    U=np.kron(rot(Y,t[2]),rot(X,t[3]))@CZ@np.kron(rot(Y,t[0]),rot(Y,t[1]))
    psi=U@np.array([1,0,0,0]); return np.real(psi.conj()@Hc@psi)
th=rng.uniform(-np.pi,np.pi,4)
# 厳密勾配（パラメータシフト則）
g=np.array([(f(th+np.pi/2*e)-f(th-np.pi/2*e))/2 for e in np.eye(4)])
# 平滑化した地形の厳密勾配：f をフーリエ展開（各変数の周波数 0,±1）→ 項ごとに e^{-σ²|S|/2}
import itertools
grid=[np.array([0,2*np.pi/3,4*np.pi/3])]*4
def smoothed_grad(sig):
    # 3 点で各変数の (c, a cos, b sin) を求めて多重フーリエ係数
    pts=np.array(list(itertools.product(*grid)))
    vals=np.array([f(p) for p in pts]).reshape(3,3,3,3)
    F=np.fft.fftn(vals)/81  # 周波数 0,1,-1
    freqs=[0,1,-1]; gr=np.zeros(4)
    for idx in itertools.product(range(3),repeat=4):
        k=np.array([freqs[i] for i in idx]); c=F[idx]
        damp=np.exp(-sig**2*np.sum(k**2)/2)
        gr+=np.real(c*1j*k*np.exp(1j*k@th))*damp
    return gr
for sig in [0.1,0.5,1.0]:
    N=400000; z=rng.normal(size=(N,4))
    vals=np.array([f(th+sig*zz) for zz in z[:N]])
    ges=(vals[:,None]*z).mean(0)/sig
    sgd=smoothed_grad(sig)
    print(f"  σ={sig}: ES 推定 {np.round(ges,3)}  平滑化地形の厳密勾配 {np.round(sgd,3)}  真の勾配 {np.round(g,3)}")
