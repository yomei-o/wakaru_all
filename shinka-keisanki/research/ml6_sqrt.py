# 三つの「2 乗の加速」：量子ウォーク、グローバー、ネステロフ。共通点は「積み上げ」か
import numpy as np
rng=np.random.default_rng(6)
print("(1) 量子ウォーク（56 のアダマール型、質量 0）と古典のランダムウォーク：広がり σ ∝ t^a")
def qwalk(T,p_deph=0.0,N=None):
    N=N or 2*T+11; psi=np.zeros((2,N),complex); psi[0,N//2]=1/np.sqrt(2); psi[1,N//2]=1j/np.sqrt(2)
    Hd=np.array([[1,1],[1,-1]])/np.sqrt(2); sig=[]
    for t in range(1,T+1):
        psi=Hd@psi
        if p_deph>0:   # 位相の乱れ（デコヒーレンス）：各マスの位相をランダムに回す
            ph=np.exp(1j*np.pi*rng.random(N)*(rng.random(N)<p_deph)); psi=psi*ph
        psi=np.array([np.roll(psi[0],1),np.roll(psi[1],-1)])
        P=np.sum(abs(psi)**2,0); x=np.arange(N)-N//2; sig.append(np.sqrt(np.sum(P*x*x)-np.sum(P*x)**2))
    return np.array(sig)
T=400; ts=np.arange(1,T+1)
for lab,p in [("量子（乱れなし）",0.0),("乱れ 1%",0.01),("乱れ 10%",0.1),("乱れ 100%",1.0)]:
    s=np.mean([qwalk(T,p) for _ in range(1 if p==0 else 8)],0)
    a=np.polyfit(np.log(ts[200:]),np.log(s[200:]),1)[0]
    print(f"    {lab:10s}: σ(400) = {s[-1]:6.1f}、後半の指数 a = {a:.3f}")
print(f"    古典のランダムウォーク：σ = √t、σ(400) = 20.0、a = 0.5")
print("\n(2) グローバー探索：N 個の中から 1 個を見つけるのに必要な回数 ∝ N^b")
ns=[];its=[]
for n in range(4,17,2):
    N=2**n; th=np.arcsin(1/np.sqrt(N)); k=int(np.round(np.pi/(4*th)-0.5)); ns.append(N); its.append(k)
    prob=np.sin((2*k+1)*th)**2
    print(f"    N = {N:6d}: {k:4d} 回（成功確率 {prob:.4f}）、古典の平均 {N/2:.0f} 回")
print(f"    指数 b = {np.polyfit(np.log(ns),np.log(its),1)[0]:.3f}（1 回ごとに振幅の角度が 2/√N ずつ積み上がる）")
print("\n(3) 条件数 κ の二次関数を 1e-8 まで下げる回数：勾配降下 vs 慣性つき（重球・ネステロフ）")
ks=[10,100,1000,10000]; gd=[];hb=[]
for kap in ks:
    lam=np.array([1.0,kap]); x0=np.array([1.0,1.0])
    x=x0.copy(); n=0; eta=1/kap
    while 0.5*np.sum(lam*x*x)>1e-8 and n<10**7: x=x-eta*lam*x; n+=1
    gd.append(n)
    # 重球法の最適パラメータ（ポリャク）
    a=4/(np.sqrt(kap)+1)**2; b=((np.sqrt(kap)-1)/(np.sqrt(kap)+1))**2
    x=x0.copy(); xp=x0.copy(); n=0
    while 0.5*np.sum(lam*x*x)>1e-8 and n<10**7: x,xp=x-a*lam*x+b*(x-xp),x; n+=1
    hb.append(n)
    print(f"    κ = {kap:6d}: 勾配降下 {gd[-1]:8d} 回、慣性つき {hb[-1]:6d} 回")
print(f"    指数：勾配降下 {np.polyfit(np.log(ks),np.log(gd),1)[0]:.3f}、慣性つき {np.polyfit(np.log(ks),np.log(hb),1)[0]:.3f}")
print("\n(4) 共通点：『前の一歩を打ち消さずに、次の一歩に積み上げる』")
print("    量子ウォーク：振幅（位相）が積み上がる → 乱れで位相が壊れると √t の拡散へ")
print("    グローバー：振幅の回転角が積み上がる → 確率は角度の 2 乗")
print("    ネステロフ・重球：速度（慣性）が積み上がる → 摩擦が強すぎると普通の勾配降下へ（86 の r < 3）")
print("\n(5) 乱れ（デコヒーレンス）の強さ p と、積み上げが続く時間：σ² ≈ D·t の D は 1/p に比例するか（長い時間 T = 1500）")
T=1500; ts=np.arange(1,T+1)
for p in [0.03,0.1,0.3,1.0]:
    s=np.mean([qwalk(T,p) for _ in range(6)],0)
    a=np.polyfit(np.log(ts[750:]),np.log(s[750:]),1)[0]; D=s[-1]**2/T
    print(f"    p = {p:4.2f}: 後半の指数 a = {a:.3f}、D = σ²/t = {D:6.2f}、D·p = {D*p:.2f}",flush=True)
print("    → 乱れの強さ p は、慣性の積み上げを壊す『摩擦』と同じ役：摩擦 γ の重球法も、1/γ より長い時間では D ∝ 1/γ の拡散になる")
