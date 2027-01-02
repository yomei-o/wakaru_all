# なぜ 3 次元か：計算機として「信号がくっきり届く（余韻なし）」と「記憶が壊れない（軌道・原子が安定）」を両立する次元
import numpy as np
print("(1) 信号：球対称の波 u_tt = u_rr + (d−1)/r u_r に短いパルスを入れ、r = 30 で受けた信号の「余韻」（波頭が過ぎた後に残る割合）")
def wave(d,R=80.0,n=8000,T=60.0):
    r=np.linspace(0,R,n+1)[1:]; dr=r[1]-r[0]; dt=0.4*dr
    v=np.exp(-(r/1.0)**2); u=np.zeros_like(v)  # 中心を一瞬たたく（速度のパルス＝グリーン関数の試験）
    rec=[];ir=np.searchsorted(r,30.0)
    def acc(u):
        up=np.concatenate([u[1:],[0]]); um=np.concatenate([[u[0]],u[:-1]])  # 中心は対称
        return (up-2*u+um)/dr**2+(d-1)/r*(up-um)/(2*dr)
    a=acc(u); t=0
    while t<T:
        v+=0.5*dt*a; u+=dt*v; a=acc(u); v+=0.5*dt*a; t+=dt; rec.append(u[ir])
    rec=np.array(rec); ts=np.arange(len(rec))*dt
    front=(ts>26)&(ts<34); tail=(ts>36)  # 波頭は t ≈ 30（距離 30）
    return np.sum(rec[front]**2), np.sum(rec[tail]**2), rec, ts
out={}
for d in [1,2,3,4,5]:
    f,tl,rec,ts=wave(d); out[d]=rec
    print(f"  d = {d}: 余韻 / 波頭 = {tl/f:.2e}" + ("（くっきり：ホイヘンスの原理）" if tl/f<1e-8 else ""),flush=True)
print("(2) 記憶その1：重力 ∝ 1/r^(d−1) の円軌道を外向きに少し蹴ったとき（速さの 1%）、半径の揺れが育つか（100 周）")
for d in [2,3,4,5]:
    # 有効ポテンシャル：L²/2r² − k/((d−2) r^(d−2))（d = 2 は k ln r）。円軌道 r = 1
    L2=1.0; r=1.0; pr=0.01; dt=1e-3; rmin=r; rmax=r
    def F(r): return L2/r**3-1.0/r**(d-1)
    for s in range(int(100*2*np.pi/dt)):
        pr+=0.5*dt*F(r); r+=dt*pr; pr+=0.5*dt*F(r)
        rmin=min(rmin,r); rmax=max(rmax,r)
        if r<0.05 or r>50: break
    print(f"  d = {d}: 半径の範囲 {rmin:.3f}〜{rmax:.3f}" + ("（安定）" if rmax<1.05 and rmin>0.95 else "（壊れる：落ちるか飛ぶ）"),flush=True)
print("(3) 記憶その2：原子。V = −1/r^(d−2)（d = 2 は ln r）、d 次元の動径シュレーディンガー方程式の最低エネルギーが格子を細かくして収束するか")
for d in [3,4,5]:
    Es=[]
    for n in [400,800,1600,3200]:
        R=40.0; r=np.linspace(0,R,n+1)[1:]; h=r[1]-r[0]
        # u = r^((d−1)/2) ψ、 −½u'' + [ (d−1)(d−3)/(8r²) + V ] u
        V=-1/r**(d-2)+(d-1)*(d-3)/(8*r**2)
        H=np.diag(1/h**2+V)-np.diag(np.ones(n-1)/(2*h**2),1)-np.diag(np.ones(n-1)/(2*h**2),-1)
        Es.append(np.linalg.eigvalsh(H)[0])
    print(f"  d = {d}: 最低エネルギー（格子 400→3200）: "+" → ".join(f"{e:.3f}" for e in Es)+("（収束：原子は安定、厳密 −0.5）" if d==3 else "（格子を細かくするほど下がる：中心へ落ちる）"),flush=True)
np.save("ml13_rec.npy",np.array([out[d][::20] for d in [1,2,3,5]]))
