# 小出の関係式：Q = (m_e + m_μ + m_τ)/(√m_e + √m_μ + √m_τ)² = 2/3 ？
import numpy as np
me,mmu,mtau=0.51099895,105.6583755,1776.86; dtau=0.12
def Q(a,b,c): return (a+b+c)/(np.sqrt(a)+np.sqrt(b)+np.sqrt(c))**2
q=Q(me,mmu,mtau); dq=(Q(me,mmu,mtau+dtau)-Q(me,mmu,mtau-dtau))/2
print(f"(1) 荷電レプトン（PDG の極質量）：Q = {q:.7f} ± {abs(dq):.7f}、2/3 との差 {(q-2/3)/abs(dq):+.2f} σ")
# τ の質量の予言
lo,hi=1700.,1850.
for _ in range(60):
    m=(lo+hi)/2
    if Q(me,mmu,m)<2/3: lo=m
    else: hi=m
print(f"    Q = 2/3 を課すと m_τ = {m:.3f} MeV（測定 1776.86 ± 0.12）")
print("    1981 年の小出の予言のときの m_τ は 1784 ± 3.6 MeV。のちの測定（1992 BES）で 1776.9 に下がり、関係式に近づいた")
cos2=(np.sqrt(me)+np.sqrt(mmu)+np.sqrt(mtau))**2/(3*(me+mmu+mtau))
print(f"(2) 幾何：ベクトル (√m_e, √m_μ, √m_τ) と (1,1,1) の角度 θ：cos²θ = 1/(3Q) = {cos2:.6f}、θ = {np.degrees(np.arccos(np.sqrt(cos2))):.4f}°（2/3 なら 45° ちょうど）")
print("(3) 他の粒子では")
for lab,(a,b,c) in {"上のクォーク（u, c, t、MS-bar 2 GeV/自分の質量）":(2.16,1270,172690),"下のクォーク（d, s, b）":(4.67,93.4,4180),"ニュートリノ（正の順、最軽 0）":(0,8.6e-3,50e-3)}.items():
    print(f"  {lab}：Q = {Q(a,b,c):.4f}")
print("(4) 偶然でどれくらい起きるか：3 つの質量を 10⁻³〜10⁴ の対数一様に選んで、|Q − 2/3| < 7e-6 となる確率")
rng=np.random.default_rng(1); N=4*10**6
M=10**rng.uniform(-3,4,(N,3)); qq=Q(M[:,0],M[:,1],M[:,2])
p=np.mean(np.abs(qq-2/3)<7e-6); print(f"  {p:.2e}（Q の取りうる範囲は 1/3〜1。4e6 回の試行）")
print("(5) 走る質量（M_Z）で計算すると：XZZ の目安 0.487, 102.7, 1746 MeV")
print(f"  Q = {Q(0.487,102.7,1746):.5f}（2/3 から 10⁻³ ずれる：極質量でだけ成り立つのは謎）")
