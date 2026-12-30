# 分岐を少しだけ許すと、次元はどう 2 から 4 へ移るか
# 子の数：0 人 p/2、1 人 1−p、2 人 p/2（平均 1、分散 p）。総数 n+1 頂点で条件づけた家系図に、増分 {−1,0,1} のラベル
# 予想：n ≪ 1/p では一本道で R ∝ n^{1/2}、n ≫ 1/p では R ∝ (n/p)^{1/4}。R√p は np だけの関数（スケーリング崩壊）
import numpy as np
from math import lgamma, log
rng=np.random.default_rng(13)
def sample_tree(n,p):
    # 子の数の多重集合：n0 = n2+1、n1 = n−2 n2。n2 の分布 ∝ (n+1)!/(n0! n1! n2!) (p/2)^{n0+n2} (1−p)^{n1}
    n2max=n//2; k=np.arange(0,n2max+1)
    lw=np.array([lgamma(n+2)-lgamma(kk+2)-lgamma(n-2*kk+1)-lgamma(kk+1)+(2*kk+1)*log(p/2)+(n-2*kk)*log(1-p) for kk in k])
    w=np.exp(lw-lw.max()); n2=rng.choice(k,p=w/w.sum())
    xi=np.array([0]*(n2+1)+[1]*(n-2*n2)+[2]*n2); rng.shuffle(xi)
    c=np.cumsum(xi-1); j=int(np.argmin(c)); xi=np.roll(xi,-(j+1))   # 巡回補題：前置順の子の数の列
    lab=np.empty(n+1,dtype=np.int64); inc=rng.integers(-1,2,size=n+1)
    stack_v=[]; stack_r=[]; lab[0]=0
    stack_v.append(0); stack_r.append(int(xi[0]))
    for v in range(1,n+1):
        while stack_r[-1]==0: stack_v.pop(); stack_r.pop()
        par=stack_v[-1]; stack_r[-1]-=1
        lab[v]=lab[par]+inc[v]
        if xi[v]>0: stack_v.append(v); stack_r.append(int(xi[v]))
    return lab.max()-lab.min()
print(f"{'p':>6} {'n':>8} {'np':>9} {'⟨R⟩':>8} {'R√p':>8}")
out=[]
for p in [0.1,0.01,0.001]:
    for n in [1000,10000,100000,1000000]:
        reps=max(3,int(3e6/n))
        R=np.mean([sample_tree(n,p) for _ in range(reps)])
        out.append((p,n,R)); print(f"{p:6g} {n:8d} {n*p:9g} {R:8.2f} {R*np.sqrt(p):8.3f}",flush=True)
np.save("qg6_out.npy",np.array(out))
