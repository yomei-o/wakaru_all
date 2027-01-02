# 学習と物理は、学習率の角度 θ だけが違う同じ更新か
# dψ/dt = −e^{iθ}(H − ⟨H⟩)ψ：θ = 0 は正規化つきの勾配降下（虚時間、学習）、θ = π/2 はシュレーディンガー方程式（物理）
# 正規化の項は向きを変えないので、解は ψ(t) ∝ Σ c_j exp(−e^{iθ}E_j t)|j⟩（厳密）
import numpy as np
n=300; L=20.0; x=np.linspace(-L/2,L/2,n); dx=x[1]-x[0]
H=np.diag(1/dx**2+0.5*x**2)-np.diag(np.ones(n-1)/(2*dx**2),1)-np.diag(np.ones(n-1)/(2*dx**2),-1)
E,Vv=np.linalg.eigh(H)
psi0=np.exp(-(x-3)**2/2); psi0/=np.linalg.norm(psi0); c=Vv.T@psi0
D=np.diag(np.ones(n-1),1)-np.diag(np.ones(n-1),-1)
def state(theta,t):
    a=c*np.exp(-np.exp(1j*theta)*(E-E[0])*t); p=Vv@a; return p/np.linalg.norm(p)
def meas(p):
    P=abs(p)**2; X=np.sum(x*P); Ee=np.real(np.conj(p)@(H@p)); vx=np.sum((x-X)**2*P)
    kk=2*np.pi*np.fft.fftfreq(n,dx); Pk=abs(np.fft.fft(p))**2; Pk/=Pk.sum(); pm=np.sum(kk*Pk); vp=np.sum((kk-pm)**2*Pk)   # 運動量はフーリエで
    return X,Ee,vx*vp
print(f"はじめ：中心 x = 3 にずらしたガウス（E = {np.real(psi0@H@psi0):.3f}、基底 {E[0]:.4f}）")
ts=np.linspace(0,12,1201)
for th in [0.0,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2]:
    o=np.array([meas(state(th,t)) for t in ts]); X=o[:,0]; Ee=o[:,1]
    zc=ts[1:][np.diff(np.sign(X))!=0]; per=2*np.mean(np.diff(zc)) if len(zc)>2 else float('nan')
    ex=Ee-E[0]; sel=(ex>1e-6)&(ts<6); dec=-np.polyfit(ts[sel],np.log(ex[sel]),1)[0] if sel.sum()>5 else float('nan')
    print(f"  θ = {th/np.pi:5.3f}π: ⟨x⟩ の周期 {per:6.3f}（理論 2π/sinθ = {2*np.pi/np.sin(th) if th>0 else float('inf'):.3f}）、"
          f"余分なエネルギーの減る速さ {dec:6.3f}（理論 2cosθ = {2*np.cos(th):.3f}）、Δx²Δp² の範囲 {o[:,2].min():.4f}〜{o[:,2].max():.4f}",flush=True)
print("→ θ = 0：振動せずに基底状態へ（学習）。θ = π/2：エネルギーを保って振動（物理）。その間は、摩擦のある振動（減衰する物理）")
print("  どの θ でも Δx²Δp² ≥ 1/4（コヒーレント状態のまま 0.25）")
