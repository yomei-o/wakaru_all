# 不確定性関係は、推定の限界（クラメール–ラオ）と滑らかさの正則化から出るか
# モデル：格子の上の振幅 ψ（確率 p = ψ²）。損失 L = ⟨V⟩ + (ħ²/2m)∫ψ'² = ⟨V⟩ + (ħ²/8m)·I_F(p)
# I_F = ∫ p'²/p（フィッシャー情報）。確率を保つ（∫ψ² = 1）勾配降下で学習する。ħ = m = 1
import numpy as np
L=24.0; n=800; x=np.linspace(-L/2,L/2,n); dx=x[1]-x[0]
def lap(f): g=np.zeros_like(f); g[1:-1]=(f[2:]-2*f[1:-1]+f[:-2])/dx**2; return g
def train(V,opt="GD",steps=120000,lr=None):
    psi=np.exp(-x**2/8); psi/=np.sqrt(np.sum(psi**2)*dx)
    lr=lr or 0.8/(4/dx**2+2*V.max())   # 安定条件（最も硬い方向に合わせる）
    m=np.zeros(n); v=np.zeros(n)
    for s in range(steps):
        g=-lap(psi)+2*V*psi        # ∂L/∂ψ（係数 2 を含めた形：2·(−½ψ'' + Vψ)）
        g=g-np.sum(g*psi)*dx*psi   # 確率を保つ方向へ射影
        if opt=="GD": psi=psi-lr*g
        else:
            m=0.9*m+0.1*g; v=0.999*v+0.001*g*g
            psi=psi-3e-4*(m/(1-0.9**(s+1)))/(np.sqrt(v/(1-0.999**(s+1)))+1e-8)
        psi/=np.sqrt(np.sum(psi**2)*dx)
    p=psi**2; mu=np.sum(x*p)*dx; vx=np.sum((x-mu)**2*p)*dx
    dpsi=np.gradient(psi,dx); p2=np.sum(dpsi**2)*dx      # ⟨p²⟩ = ħ²∫ψ'²（実の ψ）
    IF=np.sum(np.gradient(p,dx)**2/np.maximum(p,1e-300)*(p>1e-14))*dx
    E=np.sum(0.5*dpsi**2+V*p)*dx
    return vx,p2,IF,E
print("(1) 調和ポテンシャル V = ½kx²：学習後の Δx²、Δp²、積、フィッシャー情報（量子なら Δx² = 1/(2√k)、Δp² = √k/2、積 1/4）")
for k in [0.1,1.0,10.0]:
    vx,p2,IF,E=train(0.5*k*x**2)
    print(f"    k = {k:5.1f}: Δx² = {vx:.4f}（{1/(2*np.sqrt(k)):.4f}）、Δp² = {p2:.4f}（{np.sqrt(k)/2:.4f}）、Δx²Δp² = {vx*p2:.4f}、"
          f"Var·I_F = {vx*IF:.4f}（クラメール–ラオ ≥ 1）、I_F/4 = {IF/4:.4f}、E = {E:.4f}（{np.sqrt(k)/2:.4f}）",flush=True)
print("\n(2) ガウスでないポテンシャル：不等式は等号にならない")
for lab,V in [("x⁴",x**4),("二重井戸 (x²−4)²/8",(x**2-4)**2/8),("箱（|x|<2 の外は 50）",np.where(abs(x)<2,0.0,50.0))]:
    vx,p2,IF,E=train(V)
    print(f"    {lab:18s}: Δx²Δp² = {vx*p2:.4f} ≥ 1/4、Var·I_F = {vx*IF:.4f} ≥ 1、⟨p²⟩ = I_F/4 の確認 {p2:.4f} / {IF/4:.4f}",flush=True)
print("\n(3) 学習法を Adam に替えても、行き着く先（損失の最小）は同じか")
vx,p2,IF,E=train(0.5*x**2,opt="Adam",steps=60000)
print(f"    Adam、k = 1: Δx² = {vx:.4f}、Δp² = {p2:.4f}、積 {vx*p2:.4f}、E = {E:.4f}")
