# 進化で「矛盾のない手のある理論」を探す（総当たり qg19 の答えを知らない探索）
# 個体：多重項のリスト [(型, y)]。適応度 = −(量子異常の残りの二乗和) − 罰（非手・ウィッテン・大きさ）
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
T=[("(3,2)",6,3,2,1),("(3̄,2)",6,3,2,-1),("(3,1)",3,3,1,1),("(3̄,1)",3,3,1,-1),("(1,2)",2,1,2,0),("(1,1)",1,1,1,0)]
conj={0:1,1:0,2:3,3:2,4:4,5:5}; YM=9
def score(ind):
    if not ind: return -1e9,None
    a3=sum((2 if T[t][3]==2 else 1)*T[t][4] for t,y in ind)
    s3=sum((T[t][3])*y for t,y in ind if T[t][2]==3)
    s2=sum((T[t][2])*y for t,y in ind if T[t][3]==2)
    gr=sum(T[t][1]*y for t,y in ind); cu=sum(T[t][1]*y**3 for t,y in ind)
    nd=sum(T[t][2] for t,y in ind if T[t][3]==2)
    bad=sum(1 for i,(t,y) in enumerate(ind) for j,(u,z) in enumerate(ind) if i<j and u==conj[t] and z==-y)
    zero=sum(1 for t,y in ind if y==0)
    hasc=any(T[t][2]==3 for t,y in ind); has2=any(T[t][3]==2 for t,y in ind)
    an=a3**2+s3**2+s2**2+gr**2+(cu/50)**2
    pen=an+10*bad+10*zero+5*(nd%2)+20*(not hasc)+20*(not has2)
    dim=sum(T[t][1] for t,y in ind)
    return -(pen+0.01*dim), (an,bad,zero,nd%2,dim)
def mutate(ind):
    ind=list(ind); r=rng.random()
    if r<0.5 and ind:
        i=rng.integers(len(ind)); t,y=ind[i]; ind[i]=(t,int(np.clip(y+rng.choice([-2,-1,1,2]),-YM,YM)))
    elif r<0.7 and ind:
        i=rng.integers(len(ind)); ind[i]=(int(rng.integers(6)),ind[i][1])
    elif r<0.85 and len(ind)<9: ind.append((int(rng.integers(6)),int(rng.integers(-YM,YM+1))))
    elif ind: ind.pop(rng.integers(len(ind)))
    return ind
def canon(ind):
    return tuple(sorted(ind))
N=200; G=int(sys.argv[2]) if len(sys.argv)>2 else 3000
pop=[[(int(rng.integers(6)),int(rng.integers(-YM,YM+1))) for _ in range(rng.integers(2,7))] for _ in range(N)]
hit=None
for g in range(G):
    kids=[mutate(pop[rng.integers(N)]) for _ in range(N)]
    allp=pop+kids; sc=[score(p)[0] for p in allp]
    order=np.argsort(sc)[::-1]; pop=[allp[i] for i in order[:N]]
    b=score(pop[0])
    if b[1][0]==0 and b[1][1]==0 and b[1][2]==0 and b[1][3]==0 and hit is None: hit=g
    if g%500==0 or g==G-1: print(g, round(b[0],3), b[1], [(T[t][0],y) for t,y in canon(pop[0])],flush=True)
print("初めて矛盾のない手のある理論に届いた世代：",hit)
