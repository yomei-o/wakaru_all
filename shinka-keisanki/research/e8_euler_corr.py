import numpy as np
exec(open('e6_euler_poly.py').read().split('best=[]')[0])
B=np.arange(-60,61); C=np.arange(-1999,2000,2)
S=np.array([[score(int(b),int(c)) for c in C] for b in B],float)
S0=S-S.mean()
def corr(db,dc):
    a=S0[max(0,-db):S0.shape[0]-max(0,db), max(0,-dc):S0.shape[1]-max(0,dc)]
    b=S0[max(0,db):S0.shape[0]-max(0,-db)+0 if db<0 else S0.shape[0], :]
    A=S0[:S0.shape[0]-db if db>0 else None, :S0.shape[1]-dc if dc>0 else None]
    Bm=S0[db:, dc:]
    return (A*Bm).mean()/S0.var()
print(f"mean score {S.mean():.2f}, sd {S.std():.2f}")
for db,dc in [(0,1),(0,2),(0,5),(1,0),(2,0),(5,0),(1,1),(10,0),(0,20)]:
    print(f"  corr at shift (b+{db}, c+{2*dc}) = {corr(db,dc):+.3f}")
