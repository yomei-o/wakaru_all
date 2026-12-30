# 量子ウォークで「クロックが遅い場所へ落ちる」か。質量（内部の時計の速さ）を場所ごとに m·N(x)、N(x) = 1 − g x
# 等価原理：質量 m によらず同じ加速度で落ちるか
import numpy as np
def fall(m,g,T=600,N=3001,sig=40.0):
    x=np.arange(N)-N//2; th=m*(1-g*x)
    U=np.array([[np.cos(m),-1j*np.sin(m)],[-1j*np.sin(m),np.cos(m)]]); ev,V=np.linalg.eig(U); s=V[:,np.argmin(np.angle(ev))]
    env=np.exp(-x**2/(4*sig**2)); psi=np.array([s[0]*env,s[1]*env]); psi/=np.sqrt((abs(psi)**2).sum())
    c,sn=np.cos(th),np.sin(th); ts=[]; xs=[]
    for t in range(T+1):
        if t%20==0: P=(abs(psi)**2).sum(0); ts.append(t); xs.append((P*x).sum())
        a=c*psi[0]-1j*sn*psi[1]; b=-1j*sn*psi[0]+c*psi[1]; psi=np.array([np.roll(a,1),np.roll(b,-1)])
    ts=np.array(ts,float); xs=np.array(xs); A=np.polyfit(ts,xs,2)[0]*2
    return A,xs[-1]
g=1e-4
print(f"N(x) = 1 − g x、g = {g}（x が大きいほどクロックが遅い）。600 ステップでの加速度")
for m in [0.05,0.1,0.2,0.4]:
    A,xe=fall(m,g); print(f"  m = {m:4}: 加速度 {A:.3e}（g = {g:.1e}、比 {A/g:.3f}）、600 ステップ後の位置 {xe:.2f}")
print("負の場（g < 0）では逆向き：")
A,_=fall(0.1,-g); print(f"  m = 0.1, g = {-g}: 加速度 {A:.3e}")
print("質量 0：")
A,_=fall(0.0,g); print(f"  m = 0: 加速度 {A:.3e}（1 次元の光は止まった状態がなく、左右に分かれる）")
print("ずれの原因の確かめ：")
A,_=fall(0.05,g,sig=120.0,N=4001); print(f"  m = 0.05、波束を 3 倍に広げる（運動量のばらつきが 1/3）：比 {A/g:.3f}")
for m in [0.2,0.4,0.8]:
    A,_=fall(m,g,sig=120.0,N=4001); print(f"  m = {m}：比 {A/g:.3f}、格子の慣性質量の予言 m/tan m = {m/np.tan(m):.3f}")
