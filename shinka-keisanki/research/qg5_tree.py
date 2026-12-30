# ユークリッドの 2 次元量子重力（四角形分割）＝ ラベルつきの木（Cori–Vauquelin–Schaeffer）
# 木：n 本の辺を持つ一様な平面木 ＝ 臨界の分岐過程の家系図（子の数が幾何分布の Galton–Watson を n で条件づけ）
# ラベル：親から子へ {−1, 0, +1} を一様に足す ＝ 系統に沿った突然変異の積み重ね
# 四角形分割の頂点（印の点を除く）は木の頂点で、印の点からの距離 = ラベル − 最小 + 1
import numpy as np, sys
rng=np.random.default_rng(5)
def tree_labels(n):
    # 一様な平面木：+1 が n 個、−1 が n+1 個の列を巡回させて Łukasiewicz 路にし（巡回補題）、ダイク路を得る
    s=np.array([1]*n+[-1]*(n+1)); rng.shuffle(s)
    c=np.cumsum(s); k=int(np.argmin(c))           # 最初に最小になる位置の次から始める
    s=np.roll(s,-(k+1))[:-1]                        # 長さ 2n のダイク路
    lab=np.empty(n+1,dtype=np.int64); par_stack=np.empty(n+1,dtype=np.int64)
    inc=rng.integers(-1,2,size=n)
    lab[0]=0; depth=0; nv=1; par_stack[0]=0; ie=0
    for step in s:
        if step==1:
            p=par_stack[depth]; lab[nv]=lab[p]+inc[ie]; ie+=1; depth+=1; par_stack[depth]=nv; nv+=1
        else:
            depth-=1
    return lab
print("(1) 半径（ラベルの幅）の伸び方：R ∝ n^{1/d_H}")
rows=[]
for n in [1000,4000,16000,64000,256000,1024000]:
    reps=max(4,int(4e6/n))
    R=[ (lambda l:l.max()-l.min())(tree_labels(n)) for _ in range(reps)]
    rows.append((n,np.mean(R),np.std(R)/np.sqrt(reps)))
    print(f"  n={n:>8}  ⟨R⟩={np.mean(R):8.2f} ± {np.std(R)/np.sqrt(reps):.2f}   ⟨R⟩/n^(1/4)={np.mean(R)/n**0.25:.3f}  （{reps} 本）")
ns=np.array([r[0] for r in rows]); Rs=np.array([r[1] for r in rows])
print("  隣どうしの指数 d(ln R)/d(ln n) =",np.round(np.diff(np.log(Rs))/np.diff(np.log(ns)),3)," → 1/4 なら d_H = 4")
print("(2) 球の体積：印の点から距離 r 以内の頂点数 V(r) ∝ r^{d_H}（n = 4×10⁶、r ≪ 半径）")
V=None; reps=6
for _ in range(reps):
    l=tree_labels(4000000); d=l-l.min()+1
    h=np.bincount(d); v=np.cumsum(h); V=v[:60] if V is None else V[:min(len(V),60)]+v[:min(len(V),60)]
V=V/reps
for r in [2,4,8,16,32]:
    if r*2<len(V): print(f"  r={r:>3}  V={V[r]:12.1f}   局所の指数 ln(V(2r)/V(r))/ln2 = {np.log(V[2*r]/V[r])/np.log(2):.3f}" if 2*r<len(V) else "")
print("比較（CDT、番外㉓）：分岐なしでは ⟨L(t)⟩ ∝ t、体積 ∝ t² → d_H = 2")
