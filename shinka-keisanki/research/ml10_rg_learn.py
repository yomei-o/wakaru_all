# 繰り込み群 ＝ 解像度を落として学び直すこと？
# 2 次元イジング（L×L、周期境界）のサンプル → 2×2 の多数決でブロック化 → 最近接の結合 K' を最尤（擬似尤度）で学び直す
import numpy as np, sys
rng=np.random.default_rng(10)
L=int(sys.argv[1]) if len(sys.argv)>1 else 64
def sweep(s,K):
    for par in (0,1):
        nb=np.roll(s,1,0)+np.roll(s,-1,0)+np.roll(s,1,1)+np.roll(s,-1,1)
        mask=((np.add.outer(np.arange(L),np.arange(L))%2)==par)
        dE=2*K*s*nb
        acc=(rng.random((L,L))<np.exp(-np.clip(dE,0,None)))&mask
        s[acc]*=-1
    return s
def samples(K,n=150,eq=1500,gap=15):
    s=rng.choice([-1,1],size=(L,L)); out=[]
    for i in range(eq): sweep(s,K)
    for j in range(n):
        for i in range(gap): sweep(s,K)
        out.append(s.copy())
    return out
def block(s):
    b=s[0::2,0::2]+s[1::2,0::2]+s[0::2,1::2]+s[1::2,1::2]
    t=np.sign(b); z=(t==0); t[z]=rng.choice([-1,1],size=z.sum()); return t
def learnK(cfgs):
    # 擬似尤度：Σ log σ(2K s_i h_i)。ニュートン法で K を学ぶ
    X=np.concatenate([(c*(np.roll(c,1,0)+np.roll(c,-1,0)+np.roll(c,1,1)+np.roll(c,-1,1))).ravel() for c in cfgs]).astype(float)
    K=0.3
    for it in range(50):
        z=2*K*X; p=1/(1+np.exp(-z)); g=np.sum(2*X*(1-p)); H=-np.sum(4*X*X*p*(1-p)); K-=g/H
    return K
print(f"格子 {L}×{L}、2×2 の多数決でブロック化。元の K を学び直せるか（確認）と、ブロック後の K'")
res=[]
for K in [0.30,0.36,0.40,0.42,0.44,0.46,0.50]:
    cf=samples(K); K0=learnK(cf); Kb=learnK([block(c) for c in cf])
    res.append((K,K0,Kb)); print(f"  K = {K:.3f}: 元のサンプルから学んだ K = {K0:.4f}、ブロック後に学び直した K' = {Kb:.4f}、K'/K = {Kb/K:.3f}",flush=True)
res=np.array(res)
d=res[:,2]-res[:,0]; i=np.where(np.diff(np.sign(d))!=0)[0]
if len(i):
    i=i[0]; Ks=res[i,0]-d[i]*(res[i+1,0]-res[i,0])/(d[i+1]-d[i])
    sl=(res[i+1,2]-res[i,2])/(res[i+1,0]-res[i,0]); nu=np.log(2)/np.log(sl)
    print(f"学び直しの固定点 K* = {Ks:.4f}（オンサーガーの厳密 K_c = {0.5*np.log(1+np.sqrt(2)):.4f}）、傾き dK'/dK = {sl:.3f} → ν = ln2/ln(傾き) = {nu:.3f}（厳密 1）")
np.save("ml10_res.npy",res)
