import numpy as np
src=open('d2_deff_temperature.py',encoding='utf-8').read().split('cs=[')[0]
cs=[0.03,0.05,0.07,0.1,0.14,0.2,0.28,0.35,0.5,0.7,1.0,1.4]; sigs=np.geomspace(0.05,8,14)
for KK in [16,64,256]:
    exec(src.replace('n=100; K=64',f'n=100; K={KK}'))
    for a in [1.5,1.0,0.25]:
        lam,PR=make(a)
        tab=np.array([[np.mean([run(lam,s,c,seed=k) for k in range(3)]) for c in cs] for s in sigs])
        i,j=np.unravel_index(np.argmax(tab),tab.shape); b=1/cs[j]
        print(f"K={KK:4d} d_eff={PR:6.2f}: best b = {b:5.2f}   b^2 = {b*b:6.1f}   1+0.8K/d_eff = {1+0.8*KK/PR:6.1f}   b_c={np.sqrt(2*np.log(KK)):.2f}",flush=True)
