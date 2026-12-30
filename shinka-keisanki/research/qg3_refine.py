# 古典版：N(0,1) から K 個引いて最大を選ぶ分布 q(x)=K φ(x) Φ(x)^{K-1}（q ≤ Kφ）。
# 区間 [-8,8] を 2^n 個に刻み、刻んだ分布どうしの KL と、刻んだ q のエントロピーを見る。
import numpy as np
from math import erf
class norm:
    cdf=staticmethod(np.vectorize(lambda v:0.5*(1+erf(v/np.sqrt(2)))))
    pdf=staticmethod(lambda v:np.exp(-v*v/2)/np.sqrt(2*np.pi))
K=8
xs=np.linspace(-8,8,2**20+1)
F_p=norm.cdf(xs); F_q=F_p**K      # 累積分布（最大値の分布は Φ^K）
print(f"K={K}  log K={np.log(K):.5f}  連続の KL（数値積分）:",end=' ')
x=np.linspace(-10,10,100001); q=K*norm.pdf(x)*norm.cdf(x)**(K-1); p=norm.pdf(x)
m=q>1e-300; print(f"{np.trapezoid(q[m]*np.log(q[m]/p[m]),x[m]):.6f}")
print(f"{'刻み数':>8} {'KL':>10} {'エントロピー':>12} {'H + log Δ':>10}")
for n in range(1,21):
    idx=np.linspace(0,len(xs)-1,2**n+1).astype(int)
    P=np.diff(F_p[idx]); Q=np.diff(F_q[idx])
    P[0]+=F_p[0]; Q[0]+=F_q[0]; P[-1]+=1-F_p[-1]; Q[-1]+=1-F_q[-1]
    ok=(Q>0)&(P>0); kl=np.sum(Q[ok]*np.log(Q[ok]/P[ok])); H=-np.sum(Q[Q>0]*np.log(Q[Q>0]))
    d=16/2**n
    if n%2==0 or n<5: print(f"{2**n:>8} {kl:10.6f} {H:12.5f} {H+np.log(d):10.5f}")
