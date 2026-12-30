# 最良選択の山登り（K 個の試しから最良へ移る）で、大域コスト f = ⟨Z⊗…⊗Z⟩ を 0.9 まで上げるのに何世代かかるか
# 各世代で、実際の改善が速度制限 s√(2 ln K) を超えないかも数える
import numpy as np, sys
sys.argv=[sys.argv[0]]
exec(open('qm6_plateau.py',encoding='utf-8').read().split('print("(1)')[0])
rng=np.random.default_rng(281)
K=16; sig=0.1; cap=4000
print(f"K = {K}、σ = {sig}、ランダムな出発点 5 本、上限 {cap} 世代")
for n in [2,4,6,8,10]:
    D=cz_diag(n); O=zz(n,True); gens=[]; viol=0; tot=0; s_first=[]; G=[]; Bd=[]
    for r in range(5):
        th=rng.uniform(0,2*np.pi,(n,n)); fc=f(th,n,D,O)
        for g in range(cap):
            cand=[th+sig*rng.normal(size=(n,n)) for _ in range(K)]; fv=np.array([f(c,n,D,O) for c in cand])
            if g==0: s_first.append(fv.std())
            i=int(np.argmax(fv)); tot+=1
            G.append(fv[i]-fv.mean()); Bd.append(fv.std()*np.sqrt(2*np.log(K)))
            if fv[i]-fv.mean() > fv.std()*np.sqrt(2*np.log(K))+1e-12: viol+=1
            if fv[i]>fc: th=cand[i]; fc=fv[i]
            if fc>0.9: break
        gens.append(g+1)
    print(f"  n={n}  世代数 {gens}  中央値 {int(np.median(gens))}   最初の世代の試しの標準偏差 s = {np.mean(s_first):.3e}   一世代の改善の平均 {np.mean(G):.3e} ≤ 上限の平均 {np.mean(Bd):.3e}（一回ごとに上限を超えた世代 {viol}/{tot}）",flush=True)
