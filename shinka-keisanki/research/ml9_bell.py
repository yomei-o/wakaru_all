# ベルの破れを、学習モデルの「重みの種類」で比べる：CHSH S = E(a,b) + E(a,b') + E(a',b) − E(a',b') を最大化
import numpy as np, itertools
rng=np.random.default_rng(9)
# 決定論的な戦略：A の出力 (a0,a1)、B の出力 (b0,b1) ∈ {±1}。16 通り
strat=list(itertools.product([1,-1],repeat=4))
Svec=np.array([a0*b0+a0*b1+a1*b0-a1*b1 for a0,a1,b0,b1 in strat],float)
print("(1) 重み ＝ 確率（正、和 1）の混合モデル（局所的な隠れた変数）：softmax で学習")
z=rng.normal(size=16)
for s in range(3000):
    w=np.exp(z)/np.exp(z).sum(); S=w@Svec; g=w*(Svec-S); z+=0.5*g
print(f"    最大 S = {S:.4f}（上限 2）")
print("(2) 重み ＝ 符号つき（和 1、負も許す：準確率）。相関 E が ±1 に収まる『箱』だけを考える")
# 出力の同時分布 P(x,y|a,b)（x,y ∈ ±1）を 16 の決定論的戦略の符号つき混合で表す。一様な周辺、相関 E(a,b) を指定
def box(E):
    rows=[];rhs=[]
    for a in range(2):
        for b in range(2):
            for x in [1,-1]:
                for y in [1,-1]:
                    rows.append([1.0 if (st[a]==x and st[2+b]==y) else 0.0 for st in strat]); rhs.append((1+x*y*E[a][b])/4)
    A=np.array(rows); bb=np.array(rhs)
    # 負の量が最小の解を、L1 の最小化（反復的な重みつき最小二乗）で近似
    w=np.linalg.lstsq(A,bb,rcond=None)[0]
    for it in range(300):
        W=np.diag(np.abs(w)+1e-6); w=W@A.T@np.linalg.solve(A@W@A.T+1e-12*np.eye(len(bb)),bb)
    return w, np.abs(A@w-bb).max()
for lab,Ev in [("量子の最大（E = ±1/√2）",[[1/np.sqrt(2),1/np.sqrt(2)],[1/np.sqrt(2),-1/np.sqrt(2)]]),("PR 箱（E = ±1）",[[1,1],[1,-1]])]:
    w,res=box(Ev); S=Ev[0][0]+Ev[0][1]+Ev[1][0]-Ev[1][1]
    print(f"    {lab:22s}: S = {S:.4f}、重みの負の量 Σ(負の重み) = {-w[w<0].sum():.4f}、合計 {w.sum():.4f}、再現の誤差 {res:.1e}")
print("    → 負の重みを許せば S = 4（PR 箱）まで作れる。量子はその途中の 2√2 で止まる")
print("(3) 重み ＝ 複素の振幅（2 量子ビット、確率 = |振幅|²）。状態と測定の角度を学習")
def corr(psi,ta,tb):
    def M(t): return np.array([[np.cos(t),np.sin(t)],[np.sin(t),-np.cos(t)]])
    O=np.kron(M(ta),M(tb)); return np.real(np.conj(psi)@O@psi)
best=0
for trial in range(20):
    p=rng.normal(size=8); 
    for s in range(4000):
        def S_of(p):
            psi=(p[:4]+1j*p[4:])/np.linalg.norm(p[:4]+1j*p[4:]) if False else None
            v=np.array([p[0],p[1],p[2],p[3]]); v=v/np.linalg.norm(v); ang=p[4:]
            return corr(v,ang[0],ang[2])+corr(v,ang[0],ang[3])+corr(v,ang[1],ang[2])-corr(v,ang[1],ang[3])
        S0=S_of(p); gr=np.zeros(8)
        for i in range(8):
            d=np.zeros(8); d[i]=1e-5; gr[i]=(S_of(p+d)-S0)/1e-5
        p+=0.05*gr
    best=max(best,S0)
print(f"    最大 S = {best:.4f}（ツィレルソンの上限 2√2 = {2*np.sqrt(2):.4f}）")
print("(4) なぜ 2√2 か：振幅の内積は単位ベクトルの内積。E = cos(角度)、ベクトル 4 本の配置で |S| ≤ 2√2（ツィレルソン）")
print("    → 確率（正）：2、振幅（長さ 1 のベクトル）：2√2、符号つきの重み（制限なし）：4")
