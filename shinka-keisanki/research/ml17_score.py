# 量子の基底状態は「拡散モデル」のサンプリングか（ネルソンの確率力学）
# 91 で学習したモデル ψ（損失 ⟨V⟩ + ½∫ψ'²）から「スコア」s = ∇ln ψ² を取り、
# ランジュバン dx = D s dt + √(2D) dW（D = ħ/2m = 1/2）で粒子を動かす。浸透速度 u = D s、ネルソンの運動量 m u
import numpy as np
rng=np.random.default_rng(17)
L=24.0; n=1200; x=np.linspace(-L/2,L/2,n); dx=x[1]-x[0]
def lap(f): g=np.zeros_like(f); g[1:-1]=(f[2:]-2*f[1:-1]+f[:-2])/dx**2; return g
def learn(V,steps=150000):
    psi=np.exp(-x**2/8); psi/=np.sqrt(np.sum(psi**2)*dx); lr=0.8/(4/dx**2+2*V.max())
    for s in range(steps):
        g=-lap(psi)+2*V*psi; g-=np.sum(g*psi)*dx*psi; psi-=lr*g; psi/=np.sqrt(np.sum(psi**2)*dx)
    return np.abs(psi)
D=0.5
def sample(psi,W=20000,T=30.0,dt=1e-3):
    lp=np.log(np.maximum(psi**2,1e-300)); s=np.gradient(lp,dx)
    ok=lp>-500; i0,i1=np.argmax(ok),len(ok)-1-np.argmax(ok[::-1])   # ψ² が計算機の桁を下回る裾では、スコアを端の値で延ばす
    s[:i0+2]=s[i0+2]; s[i1-1:]=s[i1-2]
    p=psi**2/np.sum(psi**2); X=rng.choice(x,size=W,p=p)+rng.normal(size=W)*dx*0.1  # 最初はモデルから
    X=rng.normal(size=W)*3.0   # 最初はわざと広い雲から（学習済みモデルの分布に近づくか）
    for t in range(int(T/dt)):
        X+=D*np.interp(X,x,s)*dt+np.sqrt(2*D*dt)*rng.normal(size=W); X=np.clip(X,x[0],x[-1])
    u=D*np.interp(X,x,s)
    return X,u
print("ψ を 91 の方法で学習 → そのスコアでランジュバン → 粒子の分布と浸透運動量")
print(f"{'ポテンシャル':18s} {'Δx²(粒子)':>10s} {'Δx²(|ψ|²)':>10s} {'⟨(mu)²⟩':>9s} {'⟨p²⟩=∫ψ′²':>10s} {'Δx²⟨(mu)²⟩':>11s}")
for lab,V in [("½·0.1x²",0.05*x**2),("½x²",0.5*x**2),("½·10x²",5*x**2),("二重井戸 (x²−4)²/8",(x**2-4)**2/8),("x⁴",x**4)]:
    psi=learn(V); P=psi**2*dx; mu=np.sum(x*P); vx=np.sum((x-mu)**2*P)
    p2=np.sum(np.gradient(psi,dx)**2)*dx
    X,u=sample(psi)
    print(f"{lab:18s} {np.var(X):10.4f} {vx:10.4f} {np.mean(u**2):9.4f} {p2:10.4f} {np.var(X)*np.mean(u**2):11.4f}",flush=True)
print("量子の値：調和 k で Δx² = 1/(2√k)、⟨p²⟩ = √k/2、積 1/4。二重井戸など一般には積 ≥ 1/4")
