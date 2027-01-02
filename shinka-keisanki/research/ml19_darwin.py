# 客観的な事実は「何度も書き写された 1 ビット」か（量子ダーウィニズム）
# 系 S（1 量子ビット、a|0⟩ + b|1⟩）が、環境の N 個の量子ビットに角度 φ で「写し」を作る（制御回転）。
# 環境の f 個の断片 F と S の相互情報量 I(S:F) を f の関数で計算する
import numpy as np
from itertools import combinations
def state(N,a,phi):
    # S=0 のとき環境は |0⟩^N、S=1 のとき (cos φ|0⟩ + sin φ|1⟩)^N
    e0=np.array([1.0,0.0]); e1=np.array([np.cos(phi),np.sin(phi)])
    E0=e0; E1=e1
    for k in range(N-1): E0=np.kron(E0,e0); E1=np.kron(E1,e1)
    b=np.sqrt(1-a*a)
    return np.concatenate([a*E0,b*E1])   # 添字 = S を最上位ビット
def S_vn(rho):
    w=np.linalg.eigvalsh(rho); w=w[w>1e-14]; return -np.sum(w*np.log2(w))
def reduced(psi,N,keep):
    # 全体 N+1 量子ビット（0 番が S）。keep の量子ビットだけ残す
    t=psi.reshape([2]*(N+1)); others=[i for i in range(N+1) if i not in keep]
    t=np.transpose(t,keep+others).reshape(2**len(keep),-1); return t@t.conj().T
N=16; a=np.sqrt(0.3)
print(f"環境 N = {N}、系の確率 |a|² = 0.3（H(S) の上限 = {-(0.3*np.log2(0.3)+0.7*np.log2(0.7)):.3f} ビット）")
for phi in [np.pi/2,np.pi/4,np.pi/6,np.pi/8]:
    psi=state(N,a,phi); HS=S_vn(reduced(psi,N,[0])); row=[]
    for f in range(0,N+1):
        keep=list(range(1,f+1))
        if f==0: row.append(0.0); continue
        rest=list(range(f+1,N+1))
        HF=S_vn(reduced(psi,N,keep)) if f<=N//2 else S_vn(reduced(psi,N,[0]+rest))          # 全体は純粋：H(F) = H(S ∪ 残り)
        HSF=S_vn(reduced(psi,N,[0]+keep)) if f<N//2 else (S_vn(reduced(psi,N,rest)) if rest else 0.0)
        row.append(HS+HF-HSF)
    print(f"  写しの強さ φ = {phi/np.pi:.3f}π: H(S) = {HS:.3f}、I(S:F) を断片の大きさ f = 0..{N}："+" ".join(f"{v:.2f}" for v in row),flush=True)
print("  → 完全な写し（φ = π/2）では、環境の 1 個を見るだけで H(S) 全部がわかり、全部を見るまで台地（2H(S) は全体を見たときだけ）")
print("    弱い写しでも、数個集めれば台地に届く。同じ 1 ビットが環境に何度も書かれている（冗長度 ≈ N/台地に届く f）")
