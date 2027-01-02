# 学び直しに「次の近さ」の結合も入れる：K1（最近接）、K2（斜め）、K4（4 つの積、プラケット）を擬似尤度で学ぶ
# そのうえで、次近接を最近接に置き換えた有効結合 K_eff = K1 + 2·K2（同じ基底エネルギーを与える粗い換算）で固定点を探す
import numpy as np, sys
rng=np.random.default_rng(11)
L=int(sys.argv[1]) if len(sys.argv)>1 else 64
par=((np.add.outer(np.arange(L),np.arange(L))%2))
def sweep(s,K):
    for p in (0,1):
        nb=np.roll(s,1,0)+np.roll(s,-1,0)+np.roll(s,1,1)+np.roll(s,-1,1)
        acc=(rng.random((L,L))<np.exp(-np.clip(2*K*s*nb,0,None)))&(par==p); s[acc]*=-1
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
def local_fields(c):
    R=lambda a,i,j: np.roll(np.roll(a,i,0),j,1)
    h1=R(c,1,0)+R(c,-1,0)+R(c,0,1)+R(c,0,-1)
    h2=R(c,1,1)+R(c,1,-1)+R(c,-1,1)+R(c,-1,-1)
    # プラケット：s_i を含む 4 つの正方形の残り 3 つの積の和
    h4=(R(c,1,0)*R(c,0,1)*R(c,1,1)+R(c,-1,0)*R(c,0,1)*R(c,-1,1)+R(c,1,0)*R(c,0,-1)*R(c,1,-1)+R(c,-1,0)*R(c,0,-1)*R(c,-1,-1))
    return np.stack([h1.ravel(),h2.ravel(),h4.ravel()],1)*c.ravel()[:,None]
def learn(cfgs,k=3):
    X=np.concatenate([local_fields(c)[:,:k] for c in cfgs]).astype(float); w=np.zeros(k)
    for it in range(60):
        z=2*X@w; p=1/(1+np.exp(-z)); g=2*X.T@(1-p); H=-4*(X*(p*(1-p))[:,None]).T@X; w-=np.linalg.solve(H,g)
    return w
res=[]
for K in [0.36,0.40,0.42,0.44,0.46,0.50]:
    cf=samples(K); bc=[block(c) for c in cf]
    w1=learn(bc,1); w3=learn(bc,3); Ke=w3[0]+2*w3[1]
    res.append((K,w1[0],*w3,Ke))
    print(f"  K = {K:.2f}: 最近接だけ K' = {w1[0]:.4f} ｜ 3 つ学ぶと K1 = {w3[0]:.4f}、K2 = {w3[1]:.4f}、K4 = {w3[2]:+.4f}、K_eff = K1 + 2K2 = {Ke:.4f}",flush=True)
res=np.array(res)
for col,lab in [(1,"最近接だけ"),(5,"K1 + 2K2")]:
    d=res[:,col]-res[:,0]; i=np.where(np.diff(np.sign(d))!=0)[0]
    if len(i):
        i=i[0]; Ks=res[i,0]-d[i]*(res[i+1,0]-res[i,0])/(d[i+1]-d[i]); sl=(res[i+1,col]-res[i,col])/(res[i+1,0]-res[i,0])
        print(f"  {lab:10s}: 固定点 K* = {Ks:.4f}（厳密 0.4407）、傾き {sl:.3f} → ν = {np.log(2)/np.log(sl):.3f}（厳密 1）")
    else: print(f"  {lab}: 固定点は範囲外")
np.save("ml10b_res.npy",res)
