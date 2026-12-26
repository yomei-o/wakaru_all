import numpy as np
L=10**7; s=np.ones(L,bool); s[:2]=False
for i in range(2,int(L**.5)+1):
    if s[i]: s[i*i::i]=False
def score(b,c,a=1,nmax=200):
    seen=set(); 
    for n in range(nmax):
        v=abs(a*n*n+b*n+c)
        if v>=L or not s[v]: break
        seen.add(v)
    return len(seen)
best=[]
for b in range(-100,101):
    for c in range(-3000,3001):
        if c%2==0: continue
        sc=score(b,c)
        if sc>=35: best.append((sc,b,c))
best.sort(reverse=True)
print("top (distinct primes in initial run), a=1:",best[:12])
print("count with >=40:",sum(1 for x in best if x[0]>=40))
# discriminants
for sc,b,c in best[:6]: print(f"  n^2{b:+d}n{c:+d}: score {sc}, discriminant b^2-4c = {b*b-4*c}")
