# 切り捨てのない学び直し：同じ最終解像度（8×8 のブロック）の相関を、64 の格子を 3 回まとめたものと 32 の格子を 2 回まとめたもので一致させる
# （スウェンセンの一致法）。K'(K) を読み取り、固定点と傾き（→ ν）を求める
import numpy as np
rng=np.random.default_rng(12)
def sim(L,K,n=200,eq=1000,gap=10):
    par=((np.add.outer(np.arange(L),np.arange(L))%2)); s=rng.choice([-1,1],size=(L,L)); out=[]
    for t in range(eq+n*gap):
        for p in (0,1):
            nb=np.roll(s,1,0)+np.roll(s,-1,0)+np.roll(s,1,1)+np.roll(s,-1,1)
            acc=(rng.random((L,L))<np.exp(-np.clip(2*K*s*nb,0,None)))&(par==p); s[acc]*=-1
        if t>=eq and (t-eq)%gap==0: out.append(s.copy())
    return out
def block(s):
    b=s[0::2,0::2]+s[1::2,0::2]+s[0::2,1::2]+s[1::2,1::2]; t=np.sign(b); z=(t==0); t[z]=rng.choice([-1,1],size=z.sum()); return t
def obs(cfgs,nb):
    v=[]
    for c in cfgs:
        for i in range(nb): c=block(c)
        v.append([np.mean(c*np.roll(c,1,0)+c*np.roll(c,1,1))/2, np.mean(c*np.roll(np.roll(c,1,0),1,1)), abs(c.mean())])
    return np.mean(v,0)
Kg=np.linspace(0.36,0.52,17)
print("32 の格子を 2 回まとめた 8×8 の観測量（最近接、斜め、|磁化|）の表を作る",flush=True)
tab=np.array([obs(sim(32,k),2) for k in Kg])
out=[]
for K in [0.40,0.42,0.43,0.44,0.45,0.46,0.48]:
    o=obs(sim(64,K),3)
    Kp=[np.interp(o[j],tab[:,j],Kg) for j in range(3)]
    out.append((K,*Kp)); print(f"  K = {K:.2f}: 一致する K' = {Kp[0]:.4f}（最近接）、{Kp[1]:.4f}（斜め）、{Kp[2]:.4f}（|磁化|）",flush=True)
out=np.array(out)
for j,lab in enumerate(["最近接","斜め","|磁化|"]):
    d=out[:,1+j]-out[:,0]; i=np.where(np.diff(np.sign(d))!=0)[0]
    if len(i):
        i=i[0]; Ks=out[i,0]-d[i]*(out[i+1,0]-out[i,0])/(d[i+1]-d[i])
        sl=np.polyfit(out[:,0],out[:,1+j],1)[0]
        print(f"  {lab:5s}: 固定点 K* = {Ks:.4f}（厳密 0.4407）、傾き {sl:.3f} → ν = {np.log(2)/np.log(sl):.3f}（厳密 1）")
np.save("ml10c_res.npy",out)
