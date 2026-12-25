# d->inf reduction of sphere ES with softmax weights:
# phi* = s*E[m] - s*^2 E[Y2]/2,  m=sum w z, Y2=sum w^2, w ∝ exp(b z), z~N(0,1) iid  (REM with N levels, b=beta*sigma*R)
# optimal over s*: phi*max = E[m]^2/(2E[Y2]). Find b_opt(N).
import numpy as np
rng=np.random.default_rng(0)
bs=np.linspace(0.1,6,119)
print(" N     b_c    b_opt  b_opt/b_c  phi*max/N   N_eff/N@opt")
for N in [10,30,100,300,1000,3000,10000,100000]:
    T=max(50,2_000_000//N)
    z=rng.standard_normal((T,N))
    G=[];NE=[]
    for b in bs:
        a=b*z; a-=a.max(1,keepdims=True); w=np.exp(a); w/=w.sum(1,keepdims=True)
        m=(w*z).sum(1).mean(); y=(w*w).sum(1).mean()
        G.append(m*m/(2*y)); NE.append(1/y/N)
    i=int(np.argmax(G)); bc=np.sqrt(2*np.log(N))
    print(f"{N:6d} {bc:6.3f} {bs[i]:6.3f} {bs[i]/bc:8.3f} {G[i]/N:9.4f} {NE[i]:9.3f}")
print("annealed large-N prediction: b_opt=1, phi*max/N=1/(2e)=",1/(2*np.e)," N_eff/N=1/e=",1/np.e)
