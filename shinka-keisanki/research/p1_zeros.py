import mpmath, numpy as np, json, time
t=time.time(); g=[float(mpmath.zetazero(k).imag) for k in range(1,301)]
print("300 zeros in %.0fs, last gamma=%.2f"%(time.time()-t,g[-1]))
json.dump([round(x,6) for x in g],open('p1_zeros.json','w'))
