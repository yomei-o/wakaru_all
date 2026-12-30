# 符号つきの選択：P = N(0,1)、重み w(x) = (1 + a x)/(1 + 6a)（|w| ≤ 1、|x| ≤ 6 で打ち切り）
# Q = wP/E[w] の平均（移動）、平均の符号 ⟨s⟩ = E[w]/E|w|、Lean の上限 (φ(a+)+φ(a−))/E[w]、
# 移動した平均より先にいる個体の割合、モンテカルロでの推定誤差を見る
import numpy as np
x=np.linspace(-6,6,1200001); dx=x[1]-x[0]; p=np.exp(-x*x/2)/np.sqrt(2*np.pi); p/=p.sum()*dx
E=lambda f:np.sum(f*p)*dx
phi=lambda A:0 if A<=0 else A*np.sqrt(2*np.log(1/A))
rng=np.random.default_rng(4)
print(f"{'a':>5} {'移動 E_Q[x]':>11} {'⟨s⟩':>7} {'移動×⟨s⟩':>9} {'Lean 上限':>9} {'P(x>移動)':>10} {'MC 誤差(N=1e4)':>14}")
for a in [0.1,0.3,1,3,10,30]:
    w=(1+a*x)/(1+6*a); S=E(w); Ap=E(np.maximum(w,0)); Am=E(np.maximum(-w,0))
    d=E(w*x)/S; s=S/(Ap+Am); bd=(phi(Ap)+phi(Am))/S; beyond=E((x>d).astype(float))
    ests=[]
    for _ in range(200):
        z=rng.normal(size=10000); z=z[np.abs(z)<6]; ww=(1+a*z)/(1+6*a); ests.append(np.sum(ww*z)/np.sum(ww))
    print(f"{a:5g} {d:11.4f} {s:7.4f} {d*s:9.4f} {bd:9.3f} {beyond:10.2e} {np.std(ests):14.4f}")
print("比較：正の重みで同じ移動 d を出すには K ≳ e^{d²/2} 個から選ぶ必要がある（速度制限）")
for d in [1,3,10]: print(f"  d={d}: e^(d²/2) = {np.exp(d*d/2):.3g}")
