import mpmath as mp, time, json, numpy as np
mp.mp.dps=20
t0=time.time(); ks=list(range(6559,6861)); Z=[]
for k in ks:
    Z.append(float(mp.zetazero(k).imag))
    if time.time()-t0>560: break
json.dump({'k0':ks[0],'g':Z},open('b12_lehmer.json','w'))
print(len(Z),"zeros, %.0fs"%(time.time()-t0)); i=ks.index(6709)
print("pair:",Z[i],Z[i+1],"gap",Z[i+1]-Z[i])
