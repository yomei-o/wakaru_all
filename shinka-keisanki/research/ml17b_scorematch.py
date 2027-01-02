# 粒子の位置（データ）だけから、拡散モデルと同じ「スコアマッチング」でスコアを学ぶ。
# ヒュバリネンの損失 J = E[½ s(x)² + s′(x)]。最小値 J* = −½ I_F で、量子の運動エネルギー K = ħ² I_F/(8m) に比例：J* = −(4m/ħ²) K
import numpy as np
rng=np.random.default_rng(18)
src=open('ml17_score.py',encoding='utf-8').read(); exec(src[:src.index('print("ψ を 91')])
def fit_score(X,deg=7):
    sc=X.std(); z=X/sc
    Phi=np.stack([z**k for k in range(deg+1)],1); dPhi=np.stack([k*z**(k-1) if k>0 else 0*z for k in range(deg+1)],1)/sc
    A=Phi.T@Phi/len(X); b=-dPhi.mean(0); a=np.linalg.solve(A+1e-10*np.eye(deg+1),b)
    s=Phi@a; J=np.mean(0.5*s**2+dPhi@a); return a,sc,J,np.mean(s**2)
print(f"{'ポテンシャル':18s} {'J*（学習）':>10s} {'−½I_F（ψ）':>11s} {'K（学習）':>9s} {'K = ½∫ψ′²':>10s} {'E（学習）':>9s} {'E（ψ）':>8s}")
for lab,V in [("½x²",0.5*x**2),("½·10x²",5*x**2),("二重井戸 (x²−4)²/8",(x**2-4)**2/8),("x⁴",x**4)]:
    psi=learn(V); P=psi**2*dx
    IF=4*np.sum(np.gradient(psi,dx)**2)*dx; K=0.5*np.sum(np.gradient(psi,dx)**2)*dx; Vm=np.sum(V*P)
    X,u=sample(psi,W=40000)
    X=X[np.abs(X)<x[-1]-1]   # 端に張りついた粒（格子の外の丸め）を除く
    a,sc,J,Is=fit_score(X)
    Kl=-J/4   # K = −(ħ²/4m) J* = −J/4（ħ = m = 1）
    Vl=np.mean(np.interp(X,x,V))
    print(f"{lab:18s} {J:10.4f} {-IF/2:11.4f} {Kl:9.4f} {K:10.4f} {Kl+Vl:9.4f} {K+Vm:8.4f}",flush=True)
print("→ 粒子の位置だけから拡散モデルの方法でスコアを学ぶと、損失の最小値が量子の運動エネルギーを与え、E = K + ⟨V⟩ が基底エネルギーになる")
