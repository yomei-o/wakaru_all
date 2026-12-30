# 遠くの光は、なぜ何十億年飛んでも反応しないのか
import numpy as np
from numpy import trapezoid as tz
c=2.998e10; sT=6.652e-25; Mpc=3.086e24; yr=3.156e7
H0=67.4; h=H0/100; Om=0.315; OL=1-Om; Obh2=0.0224; Yp=0.245
H0s=H0*1e5/Mpc
nH0=(1-Yp)*Obh2*1.878e-29/1.6726e-24   # cm⁻³
def H(z): return H0s*np.sqrt(Om*(1+z)**3+OL)
print("(1) 宇宙の電子に散乱される割合（トムソン散乱、z < 6 で完全電離、He は z < 3 で二階電離）")
for zmax in [0.1,1,3,6]:
    z=np.linspace(0,zmax,20001); fHe=np.where(z<3,2,1)*Yp/(4*(1-Yp))
    ne=nH0*(1+z)**3*(1+fHe); tau=tz(ne*sT*c/((1+z)*H(z)),z)
    print(f"  z = 0〜{zmax:<4}: 光学的厚さ τ = {tau:.4f}、散乱されずに届く割合 e^(−τ) = {np.exp(-tau):.4f}")
print("  （宇宙マイクロ波背景放射は z ≈ 1100 から来るが、z ≈ 6〜1100 の間はほぼ中性で透明。Planck の測定は τ ≈ 0.054）")
z=np.linspace(0,1100,200001); age_light=tz(1/((1+z)*H(z)),z)/yr
print(f"  光が飛んできた時間（z = 1100 から）≈ {age_light:.3e} 年")
me=0.51099895e6; alpha=1/137.036; re=2.818e-13
print("\n(2) 光どうしの散乱（オイラー–ハイゼンベルク、ω ≪ m_e）：σ ≈ (973/10125π) α² r_e² (ω/m_e)⁶（重心系の ω）")
nCMB=411.0; eCMB=6.34e-4  # 平均エネルギー eV
for lab,E in [("可視光 2 eV",2.0),("X 線 10 keV",1e4)]:
    w=np.sqrt(E*eCMB); s=973/(10125*np.pi)*alpha**2*re**2*(w/me)**6
    mfp=1/(nCMB*s); print(f"  {lab} が CMB の光子とぶつかる：重心系 ω ≈ {w:.2e} eV、σ ≈ {s:.1e} cm²、平均自由行程 ≈ {mfp:.1e} cm（観測可能な宇宙 ≈ 4.4e28 cm の {mfp/4.4e28:.0e} 倍）")
print("\n(3) 高いエネルギーの光は反応する：CMB と γγ → e⁺e⁻（ブライト–ウィーラー）")
kT=2.3487e-4  # eV（2.7255 K）
def sigBW(s):
    b2=np.clip(1-4*me**2/s,0,1); b=np.sqrt(b2)
    with np.errstate(divide='ignore',invalid='ignore'):
        v=3*sT/16*(1-b2)*((3-b2**2)*np.log((1+b)/np.maximum(1-b,1e-300))-2*b*(2-b2))
    return np.where(s>4*me**2,v,0.0)
eps=np.geomspace(1e-6,1e-1,1500)   # eV
neps=eps**2/(np.pi**2*(1.9733e-5)**3)/(np.exp(eps/kT)-1)   # cm⁻³ eV⁻¹（ħc = 1.9733e-5 eV cm）
mu=np.linspace(-1,1,801)
def mfp(E):
    S=2*E*eps[:,None]*(1-mu[None,:]); inner=tz(0.5*(1-mu[None,:])*sigBW(S),mu,axis=1)
    return 1/tz(neps*inner,eps)
print(f"  CMB の光子数密度（確かめ）= {tz(neps,eps):.0f} cm⁻³")
kpc=3.086e21
for E in [1e13,1e14,3e14,1e15,2e15,1e16,1e17,1e18]:
    L=mfp(E); print(f"  E = {E:.0e} eV : 平均自由行程 {L/kpc:10.3g} kpc")
print("  （天の川の中心まで 8 kpc、アンドロメダまで 780 kpc）")
print("\n(4) 飛んでいる本人の時計：固有時間 = 経過時間 × √(1 − v²)")
for lab,E,m,T in [("光子",1,0,1.38e10),("SN1987A のニュートリノ（10 MeV、質量 0.05 eV と仮定）",1e7,0.05,1.68e5),("宇宙線の陽子 10²⁰ eV（銀河の外から 1 億年）",1e20,0.938e9,1e8)]:
    g=E/m if m>0 else np.inf; tau=T/g if m>0 else 0.0
    print(f"  {lab}: 地球の時計で {T:.3g} 年 → 本人の時計で {tau:.3g} 年（{tau*yr/3600:.3g} 時間）")
print("\n(5) ブラックホールの地平線：外から見た落下物の時計は e^(−t/4M) で止まっていく（G = c = 1、表面重力 κ = 1/4M）")
Msun_s=4.925e-6  # GM_sun/c³ 秒
for lab,Mfac in [("太陽質量",1),("天の川中心 4e6 太陽質量",4e6)]:
    tf=4*Mfac*Msun_s; S=4*np.pi*(2*Mfac*1.477e5)**2/(4*(1.616e-33)**2)  # A/4（プランク長 1.616e-33 cm 単位）
    tscr=tf*np.log(S)/(2*np.pi)*2*np.pi  # (β/2π) ln S = 4M ln S（β = 8πM）
    print(f"  {lab}: 凍結の e 倍時間 4GM/c³ = {tf:.2e} 秒、エントロピー S = {S:.1e}（{S/np.log(2):.1e} ビット）、かき混ぜ時間 4GM/c³·ln S ≈ {tf*np.log(S):.2e} 秒")
    E=Mfac*1.989e30*c**2/1e4  # J（c は cm/s）
    print(f"      マーゴラス–レヴィティンの演算速度の上限 2E/(πħ) ≈ {2*E/(np.pi*1.0546e-34):.1e} 回/秒")
print("\n(6) 反応が止まる条件：Γ = nσv < H。いまの宇宙で光子が電子にぶつかる頻度 / 膨張の速さ")
ne0=nH0*(1+2*Yp/(4*(1-Yp)))
print(f"  n_e σ_T c / H0 = {ne0*sT*c/H0s:.4f}（1 より小さい＝宇宙年齢のあいだに光子はほぼ一度もぶつからない）")
