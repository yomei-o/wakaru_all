# 量子の零点ゆらぎは、学習のノイズと同じ形か
# 本物のミニバッチ学習（線形回帰＋ラベルのノイズ）で、各固有方向の「止まらないゆらぎ」の大きさを測る
# 量子の調和振動子（質量一定）：⟨x²⟩ = ħ/(2√(m k)) ∝ k^(-1/2)、古典の熱：T/k ∝ k^(-1)
import numpy as np, sys
rng=np.random.default_rng(0)
D=16; lam=np.logspace(-2,2,D)           # 入力の分散 = 損失の曲率（ヘッセ行列の固有値）
wstar=rng.normal(size=D); sig=1.0; B=8
def run(opt,eta,steps=400000,burn=100000,b2=0.999,eps=1e-12):
    w=wstar.copy(); v=np.zeros(D); acc=np.zeros(D); n=0
    for s in range(steps):
        X=rng.normal(size=(B,D))*np.sqrt(lam); y=X@wstar+sig*rng.normal(size=B)
        g=X.T@(X@w-y)/B
        if opt=="SGD": w-=eta*g
        elif opt=="SGD・一定のノイズ": w-=eta*(lam*(w-wstar)+rng.normal(size=D)*sig/np.sqrt(B))
        elif opt=="RMSprop":
            v=b2*v+(1-b2)*g*g; w-=eta*g/(np.sqrt(v/(1-b2**(s+1)))+eps)
        elif opt=="Adam":
            if s==0: m1=np.zeros(D)
            m1=0.9*m1+0.1*g; v=b2*v+(1-b2)*g*g
            w-=eta*(m1/(1-0.9**(s+1)))/(np.sqrt(v/(1-b2**(s+1)))+eps)
        if s>=burn: acc+=(w-wstar)**2; n+=1
    return acc/n
print("曲率 k の固有方向ごとの止まらないゆらぎ ⟨δw²⟩ ∝ k^p を測る（量子なら p = −1/2、古典の熱なら −1）")
res={}
for opt,eta in [("SGD・一定のノイズ",2e-3),("SGD",2e-3),("RMSprop",2e-4),("Adam",2e-4)]:
    var=run(opt,eta); p=np.polyfit(np.log(lam),np.log(var),1)[0]; res[opt]=var
    E=0.5*lam*var; q=np.polyfit(np.log(lam),np.log(E),1)[0]
    print(f"  {opt:14s}: p = {p:+.3f}、方向ごとのエネルギー ½k⟨δw²⟩ ∝ k^{q:+.3f}（量子の零点なら ω = √k に比例で +0.5）",flush=True)
np.save("ml1_var.npy",np.array([lam]+[res[k] for k in res]))
print("\n(2) 係数：RMSprop の理論 ⟨δw²⟩ = η·√(σ²/B)/(2√k)。量子 ħ/(2√(m k)) と比べると ħ/√m = η σ/√B")
th=2e-4*sig/np.sqrt(B)/(2*np.sqrt(lam)); r=res["RMSprop"]/th
print(f"  測定 ÷ 理論 = {r.min():.3f}〜{r.max():.3f}（平均 {r.mean():.3f}）")
print("\n(3) 学習率を方向ごとに変える（η_i = η·f_i）：量子なら ⟨δw²⟩ ∝ 1/√m。質量 ↔ 1/η² か")
f=np.where(np.arange(D)%2==0,1.0,4.0)
w=wstar.copy(); v=np.zeros(D); acc=np.zeros(D); n=0
for s in range(400000):
    X=rng.normal(size=(B,D))*np.sqrt(lam); y=X@wstar+sig*rng.normal(size=B); g=X.T@(X@w-y)/B
    v=0.999*v+0.001*g*g; w-=2e-4*f*g/np.sqrt(v/(1-0.999**(s+1)))
    if s>=100000: acc+=(w-wstar)**2; n+=1
var=acc/n; ratio=var[1::2]/var[0::2]*np.sqrt(lam[0::2]/lam[1::2])**-1
print(f"  学習率 4 倍の方向 ÷ 1 倍の方向（同じ k に直して）= {np.mean(var[1::2]/np.sqrt(1/lam[1::2]))/np.mean(var[0::2]/np.sqrt(1/lam[0::2])):.2f}（η に比例なら 4、→ √m ∝ 1/η、m ∝ 1/η²）")
print("\n(4) 硬い方向（高い振動数）で法則は保たれるか。方向を 1 本ずつ独立に（ほかの方向のゆらぎがノイズに混ざらないように）")
eta=2e-4; c=sig**2/B; kc=c/eta**2
print(f"  目安：η_eff·k = η√(k/c) = 1 となる k_c = c/η² = {kc:.1e}（ω_c = √k_c = {np.sqrt(kc):.0f}）")
for k in np.logspace(2,10,9):
    w=0.0; v=0.0; a=0.0; n=0
    xs=rng.normal(size=(120000,B))*np.sqrt(k); ns=sig*rng.normal(size=(120000,B))
    for s in range(120000):
        x=xs[s]; g=x@(x*w-ns[s])/B
        v=0.999*v+0.001*g*g; w-=eta*g/np.sqrt(v/(1-0.999**(s+1)))
        if s>=40000: a+=w*w; n+=1
    print(f"  k = {k:.0e}: ⟨δw²⟩·√k ÷ 低い k の理論値 = {a/n*np.sqrt(k)/(eta*np.sqrt(c)/2):.3f}",flush=True)
