# ㉔ と ⑰：ラベルの最大値は「n 個から最大を選ぶ」。増分 {−1,0,1} はサブガウス（分散の代理 2/3）なので、
# 深さ d の頂点のラベルは σ² = (2/3)d のサブガウス。速度制限（和集合の上界）：E[max] ≤ √(2·(2/3)·H·ln(n+1))、H = 木の高さ
import numpy as np, importlib.util
spec=importlib.util.spec_from_file_location("t","qg5_tree.py")
src=open("qg5_tree.py",encoding="utf-8").read().split('print("(1)')[0]
exec(src)


# 高さ H はダイク路の最大値
x=np.linspace(-5,5,11); print("MGF の検査 (1+2cosh λ)/3 ≤ e^{λ²/3}:",bool(np.all((1+2*np.cosh(x))/3<=np.exp(x*x/3)+1e-15)))
for n in [1000,16000,256000]:
    reps=max(4,int(2e6/n)); mx=[];bd=[]
    for _ in range(reps):
        s=np.array([1]*n+[-1]*(n+1)); rng.shuffle(s); c=np.cumsum(s); k=int(np.argmin(c)); s=np.roll(s,-(k+1))[:-1]
        H=np.cumsum(s).max()
        # 同じ s からラベルを作る
        lab=np.empty(n+1,dtype=np.int64); st=np.empty(n+1,dtype=np.int64); inc=rng.integers(-1,2,size=n)
        lab[0]=0; dep=0; nv=1; st[0]=0; ie=0
        for step in s:
            if step==1: p=st[dep]; lab[nv]=lab[p]+inc[ie]; ie+=1; dep+=1; st[dep]=nv; nv+=1
            else: dep-=1
        mx.append(lab.max()); bd.append(np.sqrt(2*(2/3)*H*np.log(n+1)))
    mx=np.array(mx); bd=np.array(bd)
    print(f"n={n:>7}: ⟨max ラベル⟩={mx.mean():7.2f}  ⟨速度制限の上限⟩={bd.mean():7.2f}  比={np.mean(mx/bd):.3f}  破れた木 {int(np.sum(mx>bd))}/{reps}")
