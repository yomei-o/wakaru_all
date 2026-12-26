import numpy as np, json
g=np.array(json.load(open('p1_zeros.json')))
X=200000; s=np.ones(X+1,bool); s[:2]=False
for i in range(2,int(X**.5)+1):
    if s[i]: s[i*i::i]=False
P=np.nonzero(s)[0]; pts=[]; 
for p in P:
    q=p
    while q<=X: pts.append((np.log(q),np.log(p))); q*=p
L=np.array(pts); lu,lw=L[:,0],L[:,1]*np.exp(-L[:,0]/2)
def prime_side(u,sig):
    G=np.exp(-(u[:,None]-lu[None,:])**2/(2*sig*sig))/np.sqrt(2*np.pi)/sig
    return G@lw-np.exp(u/2+sig*sig/8)
def zero_side(u,sig,N=300):
    gg=g[:N]; return -2*(np.cos(np.outer(u,gg))*np.exp(-sig*sig*gg*gg/2)).sum(1)
u=np.linspace(2,11,4000)
for sig in [0.3,0.1,0.05,0.02,0.012]:
    a=prime_side(u,sig); b=zero_side(u,sig); 
    print(f"sigma={sig}: rms prime side {a.std():.3f}, max|prime-zeros| = {abs(a-b).max():.4f}  (zeros needed ~ gamma<{3/sig:.0f})")
