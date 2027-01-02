# 時間と更新回数：「1 回の更新」＝ 区別できる状態へ移ること（忠実度が 1/2 を切る）と定義して数える
import numpy as np
rng=np.random.default_rng(5)
hbar=1.0
print("(1) 独立な n 個の量子ビット（各 H = (ω/2)σz、はじめ |+⟩）。全体の状態が区別できるほど変わる回数と、各ビットの更新回数の合計")
w=1.0; T=200.0
for n in [1,4,16,64,256]:
    # 全体の忠実度 F(Δt) = cos^(2n)(ωΔt/2)。1/2 を切るまでの時間 τ_n
    tau=2/w*np.arccos(0.5**(1/(2*n)))
    tau1=2/w*np.arccos(0.5**0.5)
    dE_glob=w*np.sqrt(n)/2; E_mean=n*w/2
    print(f"    n = {n:4d}: 全体の更新 {T/tau:8.1f} 回、各ビットの更新の合計 {n*T/tau1:9.1f} 回、"
          f"MT の上限 2ΔE T/(πħ)·(π/2)/θ = {dE_glob*T/(np.pi/4):8.1f}、ML の上限（⟨E⟩）{E_mean*T/(np.pi/4):9.1f}")
print("    → 全体の更新は √n、各部分の更新の合計は n に比例。全体の更新の回数は足し算にならない")
print("\n(2) 相互作用するスピン鎖（イジング＋横磁場、n = 6〜12）、はじめはすべて上向き。全体の更新の回数 ÷ (ΔE t/ħ)")
def chain(n,J=1.0,h=1.0):
    d=2**n; H=np.zeros((d,d))
    idx=np.arange(d)
    for i in range(n):
        si=1-2*((idx>>i)&1); sj=1-2*((idx>>((i+1)%n))&1)
        H[idx,idx]+=-J*si*sj
        H[idx,idx^(1<<i)]+=-h
    return H
for n in [6,8,10,12]:
    H=chain(n); E,V=np.linalg.eigh(H)
    psi0=np.zeros(2**n); psi0[0]=1; c=V.T@psi0
    dE=np.sqrt(np.sum(c**2*E**2)-np.sum(c**2*E)**2)
    dt=0.002; t=0.0; cnt=0; ref=c.copy(); Tn=20.0
    while t<Tn:
        t+=dt; ct=c*np.exp(-1j*E*t)
        if abs(np.vdot(ref,ct))**2<0.5: cnt+=1; ref=ct.copy()
    print(f"    n = {n:2d}: ΔE = {dE:6.3f}、{Tn:.0f} 時間で更新 {cnt:4d} 回、更新 ÷ (ΔE t/(ħ π/4)) = {cnt/(dE*Tn/(np.pi/4)):.3f}",flush=True)
print("    → 区別できる更新の回数は、エネルギーのゆらぎ ΔE に比例（マンデルシュタム–タム）。係数は 1 以下")
print("\n(3) 宇宙全体の演算の回数（マーゴラス–レヴィティン）：dΩ/dt = 2E/(πħ)、地平線の中のエネルギー E = c⁵/(2GH)")
print("    a ∝ t^p（H = p/t）なら Ω = (t/t_Pl)²/(2πp)。c·t=一定（p = 1）で t = t_Pl √(2πΩ)")
for p,lab in [(0.5,"放射"),(2/3,"物質"),(1,"c·t=一定")]:
    tt=4.35e17/5.39e-44
    print(f"    {lab:7s}: 今日の年齢なら Ω = {tt**2/(2*np.pi*p):.2e}")
