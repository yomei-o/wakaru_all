# Adam の「慣性（モメンタム）」を運動量とみなすと、不確定性関係 Δx·Δp = 一定（曲率によらない）が出るか
# 量子の基底状態：Δx² = ħ/(2√(mk))、Δp² = ħ√(mk)/2、積 = ħ²/4（k によらない）
import numpy as np
rng=np.random.default_rng(3)
D=12; lam=np.logspace(-2,2,D); sig=1.0; B=8; ws=rng.normal(size=D)
def run(kind,eta,b1=0.9,steps=400000,burn=100000):
    w=ws.copy(); m=np.zeros(D); v=np.zeros(D); X2=np.zeros(D); P2=np.zeros(D); XP=np.zeros(D); n=0
    for s in range(steps):
        X=rng.normal(size=(B,D))*np.sqrt(lam); y=X@ws+sig*rng.normal(size=B); g=X.T@(X@w-y)/B
        v=0.999*v+0.001*g*g; vh=np.sqrt(v/(1-0.999**(s+1)))
        if kind=="Adam": m=b1*m+(1-b1)*g; step=eta*m/vh; p=-step   # 運動量 = 1 ステップの移動
        elif kind=="慣性つき SGD": m=b1*m+g; step=eta*m; p=-step
        elif kind=="RMSprop（慣性なし）": step=eta*g/vh; p=-step
        w-=step
        if s>=burn: d=w-ws; X2+=d*d; P2+=p*p; XP+=d*p; n+=1
    return X2/n,P2/n,XP/n
for kind,eta in [("Adam",2e-4),("RMSprop（慣性なし）",2e-4),("慣性つき SGD",2e-4)]:
    x2,p2,xp=run(kind,eta)
    prod=np.sqrt(x2*p2)
    sx=np.polyfit(np.log(lam),np.log(x2),1)[0]; sp=np.polyfit(np.log(lam),np.log(p2),1)[0]; sprod=np.polyfit(np.log(lam),np.log(prod),1)[0]
    print(f"{kind}: Δx² ∝ k^{sx:+.3f}, Δp² ∝ k^{sp:+.3f}, Δx·Δp ∝ k^{sprod:+.3f}（量子なら −0.5, +0.5, 0）。Δx·Δp の幅 {prod.min():.2e}〜{prod.max():.2e}",flush=True)
