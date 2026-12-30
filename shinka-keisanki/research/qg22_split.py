# 質量のそろっていない超対称：ゲージーノ（ウィーノ・グルイーノ）が軽く、スフェルミオン・ヒッグシーノ・重いヒッグスが M_S
# 測定された 3 つの結合定数から 2 つの組み合わせを決める（1 ループの整合、2 ループの走り、湯川は無視）
#   c = (−1, 3, −2)：c·α⁻¹(μ0) = (12/5)/(2π) ln(M_HC/μ0)
#   d = ( 5,−3, −2)：d·α⁻¹(μ0) = 12/(2π) ln(M_G³/μ0³)、M_G³ ≡ M_V² M_Σ（三重項は d から消える）
# ㉞の「α_s の予言が合う」は M_HC = M_G（重い粒子のしきい値なし）と同じこと
import numpy as np, sys
MZ=91.1876; aem=127.95; s2=0.23122; as_meas=0.1180; das=0.0009
bS=np.array([41/10,-19/6,-7]); BS=np.array([[199/50,27/10,44/5],[9/10,35/6,12],[11/10,9/2,-26]])
bM=np.array([33/5,1,-3]);      BM=np.array([[199/25,27/5,88/5],[9/5,25,24],[11/5,9,14]])
# 2 ループ係数の一般式の確かめ：SU(3) の B_33 = −(34/3)·9 + κ Σ S(F)(4 C2(F) + (20/3) C2(G))、ディラック 6 香り
B33=-(34/3)*9+1*(6*0.5)*(4*4/3+20/3*3); print("一般式で SM の B_33 =",B33,"（表の値 −26）")
# ワイル随伴フェルミオン（κ = 1/2）：グルイーノ S = C2 = 3、ウィーノ S = C2 = 2
dB_gl=0.5*3*(4*3+20/3*3); dB_wi=0.5*2*(4*2+20/3*2); print("グルイーノ ΔB_33 =",dB_gl,"、ウィーノ ΔB_22 =",round(dB_wi,4))
def run(a,t0,t1,b,B,n=300):
    h=(t1-t0)/n
    f=lambda a: -b/(2*np.pi)-(B@(1/a))/(8*np.pi**2)
    for _ in range(n):
        k1=f(a);k2=f(a+h/2*k1);k3=f(a+h/2*k2);k4=f(a+h*k3); a=a+h/6*(k1+2*k2+2*k3+k4)
    return a
def couplings(Mwi,Mgl,MS,as_=as_meas,mu0=1e16):
    a=np.array([0.6*(1-s2)*aem,s2*aem,1/as_]); t=np.log(MZ)
    th=sorted([(Mwi,'wi'),(Mgl,'gl')]); b=bS.copy(); B=BS.copy()
    for M,k in th:
        if M>=MS: break
        a=run(a,t,np.log(M),b,B); t=np.log(M)
        if k=='wi': b=b+np.array([0,4/3,0]); B=B+np.diag([0,dB_wi,0])
        else: b=b+np.array([0,0,2]); B=B+np.diag([0,0,dB_gl])
    a=run(a,t,np.log(MS),b,B); a=run(a,np.log(MS),np.log(mu0),bM,BM)
    MHC=mu0*np.exp(2*np.pi*(np.array([-1,3,-2])@a)/(12/5))
    MG=mu0*np.exp(2*np.pi*(np.array([5,-3,-2])@a)/12/3)
    return MHC,MG,a[1]
def tau5(MS,MHC,tb):
    s=2*tb/(1+tb**2); return 4.0e35*s**4*(MS/1e5)**2*(MHC/1e16)**2
def tau6(MX,aGinv):   # ㊱と同じ式
    mp,mpi,Vud,W,AR=0.938272,0.134977,0.974,0.131,2.5; g2=4*np.pi/aGinv
    G=mp/(32*np.pi)*(1-mpi**2/mp**2)**2*AR**2*(g2/MX**2)**2*((1+Vud**2)**2*W**2+W**2)
    return 6.582e-25/G/3.156e7
SK5,SK6=5.9e33,2.4e34
print(f"\n確かめ：全部そろえた場合（M_wi = M_gl = M_S = 2.5 TeV）")
m,g,ai=couplings(2.5e3,2.5e3,2.5e3); print(f"  M_HC = {m:.2e}, M_G = {g:.2e}, 比 {m/g:.2f}（㉞の α_s 一致なら ≈ 1）")
for lab,Mwi,Mgl in [("ゲージーノ 3 TeV（そろえる）",3e3,3e3),("AMSB 風：ウィーノ 3 TeV、グルイーノ 20 TeV（M_S ≥ 20 TeV のみ）",3e3,2e4)]:
    print(f"\n== {lab}")
    print(f"{'M_S':>8} {'M_HC':>10} {'M_G':>10} {'M_HC/M_G':>9} {'α_G⁻¹':>7} | τ5 tanβ=2,3,5 {'':>12}| τ6(M_X=M_G)")
    for MS in [3e3,1e4,3e4,1e5,3e5,1e6]:
        if MS<max(Mwi,Mgl): continue
        m,g,ai=couplings(Mwi,Mgl,MS)
        print(f"{MS:8.0e} {m:10.2e} {g:10.2e} {m/g:9.2f} {ai:7.2f} | "+" ".join(f"{tau5(MS,m,tb):8.1e}" for tb in [2,3,5])+f" | {tau6(g,ai):8.1e}")
print("\nα_s ± 1σ での M_HC/M_G の幅（ゲージーノ 3 TeV、M_S = 100 TeV）：")
for s in [+1,0,-1]:
    m,g,ai=couplings(3e3,3e3,1e5,as_meas+s*das); print(f"  α_s = {as_meas+s*das:.4f}: M_HC = {m:.2e}, M_G = {g:.2e}, 比 {m/g:.2f}")
print("\n整合スケール μ0 依存（ゲージーノ 3 TeV、M_S = 100 TeV）：")
for mu0 in [1e15,1e16,1e17]:
    m,g,ai=couplings(3e3,3e3,1e5,mu0=mu0); print(f"  μ0 = {mu0:.0e}: M_HC = {m:.2e}, M_G = {g:.2e}, 比 {m/g:.2f}")
print("\nM_HC = M_G（統一点のしきい値なし＝α_s の予言がそのまま合う）となる M_S（ウィーノ 3 TeV）：")
SK5=5.9e33; HK5=2.5e34
out=[]
for Mgl in [3e3,6e3,1e4,2e4,3e4]:
    lo,hi=np.log(Mgl),np.log(1e8); f=lambda x: (lambda r: np.log(r[0]/r[1]))(couplings(3e3,Mgl,np.exp(x)))
    if f(lo)>0: print(f"  グルイーノ {Mgl/1e3:4.0f} TeV：M_S = M_gl でもすでに M_HC > M_G（比 {np.exp(f(lo)):.2f}）"); continue
    for _ in range(50):
        m=(lo+hi)/2
        if f(m)<0: lo=m
        else: hi=m
    MS=np.exp(lo); m,g,ai=couplings(3e3,Mgl,MS)
    t=[tau5(MS,m,tb) for tb in [2,3,5]]; out.append((Mgl,MS,m,t))
    print(f"  グルイーノ {Mgl/1e3:4.0f} TeV：M_S = {MS:.2e}、M_HC = M_G = {m:.2e}、τ5 = "+", ".join(f"{x:.1e}" for x in t)+"（tanβ=2,3,5）、τ6 = %.1e"%tau6(g,ai))
