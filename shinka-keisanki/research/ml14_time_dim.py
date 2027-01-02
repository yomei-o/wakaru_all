# なぜ時間は 1 次元か：「今の状態から次を計算する」更新が、格子を細かくしても安定か
# 符号 (時間の数, 空間の数)。1 つの方向 τ を「更新の向き」に選び、残りを同時に持つ状態とする
#   (1,1) 波：u_ττ = u_xx  ／  (0,2) ラプラス：u_ττ = −u_xx  ／  (2,1) 超双曲：u_ττ = u_xx − u_ss（s はもう一つの時間）
import numpy as np
rng=np.random.default_rng(14)
def evolve(kind,n,T=1.0):
    L=2*np.pi; h=L/n; dt=0.2*h
    if kind=="(2,1)":
        u=np.sin(np.add.outer(np.arange(n),np.arange(n))*h)*1.0+1e-10*rng.normal(size=(n,n)); v=np.zeros_like(u)
        def acc(u):
            lxx=(np.roll(u,1,0)-2*u+np.roll(u,-1,0))/h**2; lss=(np.roll(u,1,1)-2*u+np.roll(u,-1,1))/h**2; return lxx-lss
    else:
        u=np.sin(np.arange(n)*h)+1e-10*rng.normal(size=n); v=np.zeros_like(u); sg=1 if kind=="(1,1)" else -1
        def acc(u): return sg*(np.roll(u,1)-2*u+np.roll(u,-1))/h**2
    a=acc(u); t=0
    while t<T:
        v+=0.5*dt*a; u+=dt*v; a=acc(u); v+=0.5*dt*a; t+=dt
        if not np.isfinite(u).all() or np.abs(u).max()>1e300: return float('inf')
    return np.abs(u).max()
print("τ = 1 まで更新したあとの最大値（最初は大きさ 1 の滑らかな波 ＋ 1e−10 の丸め誤差）")
for kind in ["(1,1)","(0,2)","(2,1)"]:
    row=[evolve(kind,n) for n in [16,32,64,128,256]]
    print(f"  {kind}: 格子 16/32/64/128/256 → "+"  ".join(f"{x:9.2e}" for x in row),flush=True)
print("理論：モード k の伸び率。(1,1) は振動 e^{±ikτ}（大きさ一定）。(0,2) は e^{kτ}、(2,1) は e^{√(k_s² − k_x²) τ}。")
print("  格子の最大の k は π/h なので、細かくするほど e^{π τ/h} で爆発する（アダマールの不適切問題）")
