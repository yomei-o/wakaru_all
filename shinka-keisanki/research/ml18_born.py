# なぜ確率は振幅の「2 乗」か：確率を保つ更新（ユニタリ）で、Σ|ψ_i|^q が保たれるのは q = 2 だけ
import numpy as np
rng=np.random.default_rng(19)
def rand_unitary(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(A); return Q*(np.diag(R)/abs(np.diag(R)))
n=16; psi=rng.normal(size=n)+1j*rng.normal(size=n); psi/=np.linalg.norm(psi)
print("(1) 16 成分の状態に、ランダムなユニタリを 100 回かける。Σ|ψ|^q の最小〜最大（最初 = 1 になるよう q ごとに規格化）")
for q in [1,1.5,2,3,4]:
    p=psi/np.sum(abs(psi)**q)**(1/q); vals=[]
    for t in range(100):
        p=rand_unitary(n)@p; vals.append(np.sum(abs(p)**q))
    print(f"    q = {q:3.1f}: {min(vals):.6f}〜{max(vals):.6f}" + ("（保たれる）" if max(vals)-min(vals)<1e-9 else ""))
print("(2) 小さな回転（2 成分の間の角 θ、91 の物理の時間の 1 歩）での変化 d/dθ Σ|ψ|^q")
a,b=0.8,0.6
for q in [1,2,3]:
    f=lambda th: abs(np.cos(th)*a-np.sin(th)*b)**q+abs(np.sin(th)*a+np.cos(th)*b)**q
    print(f"    q = {q}: 変化率 {(f(1e-6)-f(-1e-6))/2e-6:+.6f}")
print("(3) 干渉：二つの道の振幅 1/√2 ずつを足す・引くと、確率は q = 2 で 1 と 0（打ち消し）。確率の合計は 1 のまま")
for q in [1,2,3]:
    s=abs((1+1)/2)**q+abs((1-1)/2)**q; print(f"    q = {q}: 合計 {s:.4f}、元の合計 {2*abs(1/np.sqrt(2))**q*0+ (abs(1/np.sqrt(2))**q*2):.4f}")
