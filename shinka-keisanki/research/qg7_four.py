# 二つのつまみ：分岐（家系図が枝分かれするか）× 突然変異（系統に沿ってラベルが揺れるか）
# 半径 R = 家系図の深さ（突然変異なし）または ラベルの幅（突然変異あり）。R ∝ n^{1/d_H}
import numpy as np
rng=np.random.default_rng(7)
def tree(n):
    s=np.array([1]*n+[-1]*(n+1)); rng.shuffle(s)
    c=np.cumsum(s); k=int(np.argmin(c)); s=np.roll(s,-(k+1))[:-1]
    inc=rng.integers(-1,2,size=n); lab=np.empty(n+1,np.int64); dep=np.empty(n+1,np.int64)
    st=np.empty(n+1,np.int64); lab[0]=0; dep[0]=0; d=0; nv=1; st[0]=0; ie=0
    for x in s:
        if x==1:
            p=st[d]; lab[nv]=lab[p]+inc[ie]; dep[nv]=d+1; ie+=1; d+=1; st[d]=nv; nv+=1
        else: d-=1
    return dep.max(), lab.max()-lab.min(), np.bincount(np.diff(np.concatenate(([-1],np.where(dep==1)[0],[n+1])))[1:-1]) if False else 0
def line(n):
    w=np.cumsum(rng.integers(-1,2,size=n)); return n, w.max()-min(w.min(),0) if w.max()>0 else -min(w.min(),0)
ns=[1000,4000,16000,64000,256000]
res={k:[] for k in ["線","線＋変異","木","木＋変異"]}
for n in ns:
    reps=max(6,int(3e6/n)); L=[];LM=[];T=[];TM=[]
    for _ in range(reps):
        a,b=line(n); L.append(a); LM.append(b)
        h,r,_=tree(n); T.append(h); TM.append(r)
    for k,v in zip(res,[L,LM,T,TM]): res[k].append(np.mean(v))
    print(f"n={n:>7}  線 {np.mean(L):8.0f}  線＋変異 {np.mean(LM):8.1f}  木 {np.mean(T):8.1f}  木＋変異 {np.mean(TM):7.1f}",flush=True)
for k,v in res.items():
    e=np.diff(np.log(v))/np.diff(np.log(ns)); print(f"{k:6}  指数 {np.round(e,3)}  → d_H ≈ {1/e[-1]:.2f}")
# 赤ちゃん宇宙：家系図の部分木の大きさの分布 P(B) ∝ B^{γ−2}（木なら γ = 1/2、つまり B^{−3/2}）
n=200000; sz=[]
for _ in range(5):
    s=np.array([1]*n+[-1]*(n+1)); rng.shuffle(s); c=np.cumsum(s); k=int(np.argmin(c)); s=np.roll(s,-(k+1))[:-1]
    # 各頂点の部分木の大きさ：ダイク路で上がった位置から同じ高さに戻るまでの長さ/2 + 1
    h=np.concatenate(([0],np.cumsum(s))); st=[]; 
    for i,x in enumerate(s):
        if x==1: st.append(i)
        else: j=st.pop(); sz.append((i-j+1)//2)
sz=np.array(sz); bins=np.unique(np.logspace(0,4,17).astype(int)); cnt=np.histogram(sz,bins)[0]/np.diff(bins)
m=(cnt>0)&(bins[:-1]>=4)&(bins[:-1]<=2000)
g=np.polyfit(np.log(np.sqrt(bins[:-1]*bins[1:]))[m],np.log(cnt[m]),1)[0]
print(f"赤ちゃん宇宙（部分木）の大きさの分布の傾き {g:.3f}（B^(γ−2) で γ = 1/2 なら −1.5）→ γ ≈ {g+2:.3f}")
