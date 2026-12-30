# フレーバーの謎：質量と混合角は、一つの数 λ ≈ 0.22 のべき乗か
import numpy as np
lam=0.22500
# M_Z での走る質量（GeV、Xing–Zhang–Zhou 2008 の中心値の目安）
mZ={'u':1.27e-3,'c':0.619,'t':171.7,'d':2.90e-3,'s':0.055,'b':2.89,'e':0.487e-3,'mu':0.1027,'tau':1.746}
print("(1) 各世代の質量を 3 世代目で割り、λ = 0.225 の何乗かを見る：n = ln(m/m₃)/ln λ")
for sec,(a,b,c) in {'上のクォーク':('u','c','t'),'下のクォーク':('d','s','b'),'荷電レプトン':('e','mu','tau')}.items():
    n1=np.log(mZ[a]/mZ[c])/np.log(lam); n2=np.log(mZ[b]/mZ[c])/np.log(lam)
    print(f"  {sec}：1 世代 n = {n1:.2f}、2 世代 n = {n2:.2f}")
print("\n(2) 混合角（CKM、PDG）と λ のべき（λ は |V_us| そのものなので 1 行目は定義）")
V={'us':0.22500,'cb':0.04182,'ub':0.00369,'td':0.00857}
for k,(v,p) in {'V_us':(V['us'],1),'V_cb':(V['cb'],2),'V_ub':(V['ub'],3),'V_td':(V['td'],3)}.items():
    print(f"  |{k}| = {v:.5f}、λ^{p} = {lam**p:.5f}、比 {v/lam**p:.2f}、べき ln|V|/ln λ = {np.log(v)/np.log(lam):.2f}")
print("\n(3) 混合角と質量の比（ガット–サルトリ–トニン 1968）：|V_us| ≈ √(m_d/m_s)")
for lab,md,ms in [("PDG 2 GeV の値 m_d = 4.67, m_s = 93.4 MeV",4.67,93.4),("M_Z の値 2.90, 55 MeV",2.90,55.0)]:
    print(f"  {lab}：√(m_d/m_s) = {np.sqrt(md/ms):.4f}（|V_us| = 0.2250）")
print(f"  同じ形の他の候補：√(m_u/m_c) = {np.sqrt(mZ['u']/mZ['c']):.4f}、√(m_s/m_b) = {np.sqrt(mZ['s']/mZ['b']):.4f}（|V_cb| = 0.0418）、m_s/m_b = {mZ['s']/mZ['b']:.4f}")
print("\n(4) 偶然でどれくらい起きるか：m_d/m_s を対数一様に 1e-3〜1 から選んだとき、√ が |V_us| の ±1% に入る確率")
rng=np.random.default_rng(0); r=10**rng.uniform(-3,0,10**6); p=np.mean(np.abs(np.sqrt(r)/0.225-1)<0.01)
print(f"  {p:.4f}（ただし「どの比をどの角と比べるか」の選び方を数えると、何通りも試せる：見かけより偶然に起きやすい）")
print("\n(5) フロッガット–ニールセン（1979）：質量 ∝ ε^(q_i + q_j)（q は世代ごとの整数の「重さ」、ε ≈ λ）")
qQ=[3,2,0]; qu=[5,2,0]; qd=[1,0,0]
print("  例：q(Q) = (3,2,0)、q(u) = (5,2,0)、q(d) = (1,0,0)（教科書的な一例）で、対角の目安")
for nm,(a,b) in {'u':(qQ[0],qu[0]),'c':(qQ[1],qu[1]),'t':(qQ[2],qu[2])}.items(): print(f"    m_{nm}/m_t ~ ε^{a+b} = {lam**(a+b):.1e}（実際 {mZ[nm]/mZ['t']:.1e}）")
for nm,(a,b) in {'d':(qQ[0],qd[0]),'s':(qQ[1],qd[1]),'b':(qQ[2],qd[2])}.items(): print(f"    m_{nm}/m_b ~ ε^{a+b} = {lam**(a+b):.1e}（実際 {mZ[nm]/mZ['b']:.1e}）")
print(f"    混合 V_us ~ ε^(3−2) = {lam:.3f}、V_cb ~ ε^(2−0) = {lam**2:.3f}、V_ub ~ ε^(3−0) = {lam**3:.4f}")
