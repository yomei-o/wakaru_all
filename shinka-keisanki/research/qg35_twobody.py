# 物質が自分でクロックを遅らせ、その遅れが隣へ局所的に伝わり、相手を引き寄せるか
# 二つの量子ウォーク A、B（質量 mA、mB）＋ 場 φ（同じ格子の局所的な波動方程式、伝わる速さ 1 マス/ステップ）
#   φ_tt = φ_xx − μ²φ − κ (mA ρA + mB ρB)、 クロック N(x) = 1 + φ(x)（φ < 0 で遅い）
#   各粒子の混ぜる角度 = m · N(x)
import numpy as np
L=3001; x=np.arange(L)-L//2
def packet(m,x0,sig):
    U=np.array([[np.cos(m),-1j*np.sin(m)],[-1j*np.sin(m),np.cos(m)]]); ev,V=np.linalg.eig(U); s=V[:,np.argmin(np.angle(ev))]
    env=np.exp(-(x-x0)**2/(4*sig**2)); p=np.array([s[0]*env,s[1]*env]); return p/np.sqrt((abs(p)**2).sum())
def step(p,th):
    c,s=np.cos(th),np.sin(th); a=c*p[0]-1j*s*p[1]; b=-1j*s*p[0]+c*p[1]; return np.array([np.roll(a,1),np.roll(b,-1)])
def run(mA,mB,D,kap,T,mu=1/600,sig=30,field=True,onlyB=False):
    A=packet(mA,-D/2,sig); B=packet(mB,D/2,sig); phi=np.zeros(L); phio=np.zeros(L); out=[]
    for t in range(T+1):
        rA=(abs(A)**2).sum(0); rB=(abs(B)**2).sum(0)
        if t%25==0: out.append((t,(rA*x).sum(),(rB*x).sum()))
        src=(0 if onlyB else mA*rA)+mB*rB
        lap=np.roll(phi,1)+np.roll(phi,-1)-2*phi
        phin=2*phi-phio+lap-mu*mu*phi-kap*src; phio,phi=phi,phin
        N=1+phi if field else np.ones(L)
        A=step(A,mA*N); B=step(B,mB*N)
    return np.array(out)
D=400; kap=4e-4; T=1400
o=run(0.3,0.15,D,kap,T); o0=run(0.3,0.15,D,kap,T,field=False)
dA=o[:,1]-o0[:,1]; dB=o[:,2]-o0[:,2]
print(f"距離 {D} マス、mA = 0.3、mB = 0.15。場なしの動き（広がりの偏り）を引いた変位")
for i in range(0,len(o),4):
    print(f"  t = {int(o[i,0]):5d}: A の変位 {dA[i]:+8.3f}、B の変位 {dB[i]:+8.3f}、mA·ΔA + mB·ΔB = {0.3*dA[i]+0.15*dB[i]:+.3f}")
# 信号の到着：B だけを源にしたとき、A が動き出す時刻
o1=run(0.3,0.15,D,kap,700,onlyB=True); o10=run(0.3,0.15,D,kap,700,field=False); dA1=o1[:,1]-o10[:,1]
print("\nB だけが場を作るとき、A（左、距離 400）の変位：場は 1 マス/ステップで伝わる")
for i in range(len(o1)):
    t=int(o1[i,0])
    if t%50==0: print(f"  t = {t:4d}: {dA1[i]:+.2e}")
