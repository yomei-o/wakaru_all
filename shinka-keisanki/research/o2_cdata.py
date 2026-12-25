import numpy as np, json
N=1200
def S_ferm(Cm,l):
    e=np.linalg.eigvalsh(Cm[:l,:l]); e=np.clip(e,1e-12,1-1e-12); return float(-np.sum(e*np.log(e)+(1-e)*np.log(1-e)))
ls=np.unique((np.geomspace(2,200,30)/2).astype(int)*2)
out={'l':ls.tolist()}
for d in [0.0,0.01,0.02,0.05,0.1,0.2]:
    h=np.zeros((N,N))
    for i in range(N): j=(i+1)%N; t=1+(d if i%2==0 else -d); h[i,j]=h[j,i]=-t
    w,U=np.linalg.eigh(h); Cm=U[:,w<0]@U[:,w<0].T
    S=np.array([S_ferm(Cm,l) for l in ls]); c=3*np.gradient(S,np.log(ls))
    out[str(d)]=[round(float(x),3) for x in c]
json.dump(out,open('o2_cdata.json','w')); print(json.dumps(out)[:400])
