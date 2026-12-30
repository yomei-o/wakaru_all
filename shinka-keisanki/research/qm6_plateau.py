# 量子回路の不毛な高原と選択の速度制限
# 回路：各層で全量子ビットに RY(θ)、その後 CZ のはしご。深さ = n 層。コスト f(θ) = ⟨Z⊗Z⊗…⊗Z⟩（大域）と ⟨Z₁Z₂⟩（局所）
# (1) ランダムな θ での f の分散（高原なら ∝ 2^{−n}）
# (2) 一点 θ₀ のまわりで K 個の試し θ₀ + σε から最良を選んだときの改善 E[max f] − f(θ₀) と、速度制限 s√(2 ln K)（s = 試しの f の標準偏差）
import numpy as np
rng=np.random.default_rng(28)
def apply_ry(psi,n,q,th):
    c,s=np.cos(th/2),np.sin(th/2); psi=psi.reshape(2**q,2,-1)
    a=psi[:,0,:].copy(); b=psi[:,1,:].copy(); psi[:,0,:]=c*a-s*b; psi[:,1,:]=s*a+c*b
    return psi.reshape(-1)
def cz_diag(n):
    idx=np.arange(2**n); d=np.ones(2**n)
    for q in range(n-1):
        b1=(idx>>(n-1-q))&1; b2=(idx>>(n-2-q))&1; d*=np.where(b1&b2,-1,1)
    return d
def zz(n,glob):
    idx=np.arange(2**n)
    if glob: return np.array([(-1)**bin(i).count('1') for i in idx],float)
    return (1-2*((idx>>(n-1))&1))*(1-2*((idx>>(n-2))&1)).astype(float)
def f(theta,n,D,O):
    psi=np.zeros(2**n); psi[0]=1
    for l in range(n):
        for q in range(n): psi=apply_ry(psi,n,q,theta[l,q])
        psi=psi*D
    return float(np.sum(O*psi*psi))
print("(1) ランダムな θ での分散")
for glob in [True,False]:
    print("  大域 Z⊗…⊗Z" if glob else "  局所 Z₁Z₂")
    for n in [2,4,6,8,10]:
        D=cz_diag(n); O=zz(n,glob); v=[f(rng.uniform(0,2*np.pi,(n,n)),n,D,O) for _ in range(400)]
        print(f"    n={n:>2}  Var f = {np.var(v):.3e}   2^-n = {2.0**-n:.3e}",flush=True)
print("(2) 選択の改善と速度制限（大域コスト、σ = 0.1、ランダムな θ₀ 20 点の平均）")
K_list=[4,16,64]
for n in [2,4,6,8,10]:
    D=cz_diag(n); O=zz(n,True)
    gains={K:[] for K in K_list}; bounds={K:[] for K in K_list}
    for _ in range(20):
        th0=rng.uniform(0,2*np.pi,(n,n)); f0=f(th0,n,D,O)
        pool=np.array([f(th0+0.1*rng.normal(size=(n,n)),n,D,O) for _ in range(256)])
        s=pool.std(); m=pool.mean()
        for K in K_list:
            best=pool[:(256//K)*K].reshape(-1,K).max(1).mean()
            gains[K].append(best-m); bounds[K].append(s*np.sqrt(2*np.log(K)))
    print(f"  n={n:>2}  "+"  ".join(f"K={K}: 改善 {np.mean(gains[K]):.2e} ≤ 上限 {np.mean(bounds[K]):.2e}" for K in K_list),flush=True)
