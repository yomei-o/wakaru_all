import numpy as np, json
exec(open('b7_zero_ode_c2.py').read().split('for N in')[0].replace('def vel(z):','def vel_old(z):'))
N=300; X=x0[N-1]; I=(np.log(X/(4*np.pi))+1)/(4*np.pi*X)
def vel(z):
    D=z[:,None]-z[None,:]; np.fill_diagonal(D,np.inf); return 2*(1/D).sum(1)-4*z*I
o,m=run(N); print("N=300 + tail:",o,m)
