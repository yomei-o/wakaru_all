# 標準模型は何ビットか：量子異常の各条件が、候補の理論を何ビット削ったか
# 候補：型 6 種の多重集合（成分 ≤ DMAX、多重項 ≤ KMAX）× 電荷（0 でない整数 |y| ≤ 9、同じ型の中は並べ替えを同一視）
# 条件を順に課す：(A) SU(3)³・ウィッテン・色と二重項の両方がある（型だけで決まる）
#                (B) 線形 3 本（SU(3)²U(1)、SU(2)²U(1)、重力）(C) 三次 U(1)³ (D) 手がある（質量項なし）
import itertools, numpy as np, sys, math
from math import comb
T=[("(3,2)",6,3,2,1),("(3̄,2)",6,3,2,-1),("(3,1)",3,3,1,1),("(3̄,1)",3,3,1,-1),("(1,2)",2,1,2,0),("(1,1)",1,1,1,0)]
conj={0:1,1:0,2:3,3:2,4:4,5:5}
DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 15; KMAX=int(sys.argv[2]) if len(sys.argv)>2 else 5; YM=int(sys.argv[3]) if len(sys.argv)>3 else 9
vals=np.array([v for v in range(-YM,YM+1) if v!=0]); V=len(vals)
def multisets():
    out=[]
    def rec(i,cur,d):
        if i==len(T):
            if cur and len(cur)<=KMAX: out.append(tuple(cur))
            return
        k=0
        while d+k*T[i][1]<=DMAX:
            rec(i+1,cur+[i]*k,d+k*T[i][1]); k+=1
    rec(0,[],0); return out
def ncharge(ms):  # 同じ型の中は多重集合として数える
    n=1
    for t in set(ms):
        m=ms.count(t); n*=comb(V+m-1,m)
    return n
cnt={'all':0,'A':0,'B':0,'C':0,'D':0,'Bch':0}
for ms in multisets():
    N=ncharge(ms); cnt['all']+=N
    a3=sum(2*T[i][4] if T[i][3]==2 else T[i][4] for i in ms)
    nd=sum(T[i][2] for i in ms if T[i][3]==2)
    if a3!=0 or nd%2 or not any(T[i][2]==3 for i in ms) or not any(T[i][3]==2 for i in ms): continue
    cnt['A']+=N; k=len(ms)
    dims=np.array([T[i][1] for i in ms]); c3=np.array([T[i][3] if T[i][2]==3 else 0 for i in ms]); c2=np.array([T[i][2] if T[i][3]==2 else 0 for i in ms])
    G=np.array(np.meshgrid(*([vals]*k),indexing='ij')).reshape(k,-1)
    m=np.ones(G.shape[1],bool)
    for j in range(1,k):
        if ms[j]==ms[j-1]: m&=G[j]>=G[j-1]
    m&=(c3@G==0)&(c2@G==0)&(dims@G==0); cnt['B']+=int(m.sum())
    ch=np.ones_like(m)
    for p in range(k):
        for q in range(k):
            if p!=q and ms[q]==conj[ms[p]]: ch&=~(G[q]==-G[p])
    cnt['Bch']+=int((m&ch).sum())
    m&=(dims@(G**3)==0); cnt['C']+=int(m.sum())
    m&=ch
    cnt['D']+=int(m.sum())
L=lambda x: math.log2(x) if x>0 else float('nan')
print(f"成分 ≤ {DMAX}、多重項 ≤ {KMAX}、|y| ≤ {YM}（0 を除く {V} 値）")
prev=None
for k,lab in [('all','候補すべて'),('A','(A) SU(3)³・ウィッテン・両方ある'),('B','(B) ＋線形 3 本'),('C','(C) ＋三次'),('D','(D) ＋手がある')]:
    s=f"  {lab:<24} {cnt[k]:>16,d} 個 = {L(cnt[k]):6.2f} ビット"
    if prev: s+=f"   この条件が削った量 {L(prev)-L(cnt[k]):6.2f} ビット"
    print(s); prev=cnt[k]
print(f"  残った解は（符号の反転 2 × 色の共役 2 × 全体の倍数）で同じものを数えている。本質的に 1 個なら残りは log2(4) = 2 ビット")
print(f"  順番を入れ替えると：線形のあと「手がある」で {L(cnt['B'])-L(cnt['Bch']):.2f} ビット（残り {cnt['Bch']} 個）、そのあと三次で {L(cnt['Bch'])-L(cnt['D']):.2f} ビット")
