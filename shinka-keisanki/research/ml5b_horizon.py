# 地平線のエネルギーはビット数の平方根か（今日の値で）
import numpy as np
c=2.998e8; G=6.674e-11; hbar=1.0546e-34; H0=67.4e3/3.086e22
lP=np.sqrt(hbar*G/c**3); EP=np.sqrt(hbar*c**5/G); tP=lP/c
R=c/H0; N=np.pi*(R/lP)**2; E=c**4*R/(2*G)
print(f"R/ℓ_P = {R/lP:.3e}、N = π(R/ℓ_P)² = {N:.3e}、√N = {np.sqrt(N):.3e}")
print(f"地平線のエネルギー E = c⁴R/(2G) = {E:.3e} J = {E/EP:.3e} E_P、√N/(2√π) = {np.sqrt(N)/(2*np.sqrt(np.pi)):.3e}")
rate=2*E/(np.pi*hbar)*tP
print(f"1 プランク時間あたりの区別できる更新（ML）2E t_P/(πħ) = {rate:.3e} = {rate/np.sqrt(N):.3f} √N")
TH=hbar*H0/(2*np.pi)   # ド・ジッターの温度（エネルギー）
print(f"パドマナバンの等分配 E = ½ N k T_H（T_H = ħH/2π）：½ N T_H = {0.5*N*TH:.3e} J（E との比 {0.5*N*TH/E:.3f}）")
print("→ 地平線では、エネルギー = √(ビット数) × プランクのエネルギー × 定数 ＝ 『1 ビットあたり温度 T_H』と同じこと")
