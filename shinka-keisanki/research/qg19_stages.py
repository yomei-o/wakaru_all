# 最小の矛盾のない「手のある」理論を総当たりで探す
# 群 SU(3)×SU(2)×U(1)。左巻きワイル多重項の型：(3,2)(3̄,2)(3,1)(3̄,1)(1,2)(1,1)、ハイパー電荷 y は整数
# 条件：SU(3)³、SU(3)²U(1)、SU(2)²U(1)、重力²U(1)、U(1)³、ウィッテン（二重項の数が偶数）
# 手がある：質量項 (R,y)(R̄,−y) が書けない、y=0 の一重項なし、どの型も U(1) で荷電（すべて y≠0）
import itertools, numpy as np, sys
T=[("(3,2)",6,3,2,1),("(3̄,2)",6,3,2,-1),("(3,1)",3,3,1,1),("(3̄,1)",3,3,1,-1),("(1,2)",2,1,2,0),("(1,1)",1,1,1,0)]
# 名前, 次元, 色の次元, SU(2) の次元, SU(3)³ の係数
DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 15; YM=int(sys.argv[2]) if len(sys.argv)>2 else 9
def multisets(dmax):
    out=[]
    def rec(i,cur,d):
        if i==len(T):
            if cur: out.append(tuple(cur))
            return
        k=0
        while d+k*T[i][1]<=dmax:
            rec(i+1,cur+[i]*k,d+k*T[i][1]); k+=1
    rec(0,[],0); return out
conj={0:1,1:0,2:3,3:2,4:4,5:5}
NOW='now' in sys.argv; NOCUB='nocub' in sys.argv
sols=[]; skipped=[]; KMAX=int(sys.argv[3]) if len(sys.argv)>3 else 6
for ms in multisets(DMAX):
    a3=sum(2*T[i][4] if T[i][3]==2 else T[i][4] for i in ms)
    if a3!=0: continue
    nd=sum(T[i][2] for i in ms if T[i][3]==2)
    if nd%2 and not NOW: continue
    if not any(T[i][2]==3 for i in ms) or not any(T[i][3]==2 for i in ms): continue
    k=len(ms)
    if k>KMAX: skipped.append(ms); continue
    vals=np.array([v for v in range(-YM,YM+1) if v!=0],dtype=np.int64)
    dims=np.array([T[i][1] for i in ms]); c3=np.array([T[i][3] if T[i][2]==3 else 0 for i in ms])
    c2=np.array([T[i][2] if T[i][3]==2 else 0 for i in ms])
    for y0 in vals:
        grids=np.meshgrid(*([vals]*(k-2)),indexing='ij') if k>2 else []
        Y=[np.full(grids[0].shape if k>2 else (1,),y0)]+[g.ravel() for g in grids]
        Y=[np.broadcast_to(a.ravel(),Y[-1].ravel().shape if k>2 else (1,)).copy() for a in Y]
        s=sum(dims[j]*Y[j] for j in range(k-1))
        m=(s%dims[k-1]==0); yl=-s//dims[k-1]; m&=(yl!=0)&(np.abs(yl)<=YM)
        Y.append(yl)
        for j in range(1,k):
            if ms[j]==ms[j-1]: m&=(Y[j]>=Y[j-1])
        m&=(sum(c3[j]*Y[j] for j in range(k))==0)&(sum(c2[j]*Y[j] for j in range(k))==0)
        if not NOCUB: m&=(sum(dims[j]*Y[j]**3 for j in range(k))==0)
        for p_ in range(k):
            for q in range(k):
                if p_!=q and ms[q]==conj[ms[p_]]: m&=~(Y[q]==-Y[p_])
        for idx in np.nonzero(m)[0]:
            y=np.array([Y[j][idx] for j in range(k)]); g=np.gcd.reduce(np.abs(y)); y=y//g
            sols.append((int(dims.sum()),tuple(T[i][0] for i in ms),tuple(int(v) for v in y)))
sols=sorted(set(sols))
print(f"次元 ≤ {DMAX}、|y| ≤ {YM} の解（gcd で規格化、符号違いも含む）：{len(sols)} 個")
for s in sols[:12]: print(s)
import collections; print(collections.Counter(s[0] for s in sols))
print("多重項の数が KMAX を超えて調べなかった型の組：",len(skipped))
