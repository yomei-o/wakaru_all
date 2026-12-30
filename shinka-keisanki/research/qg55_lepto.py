# 物質が残った理由：重いニュートリノの崩壊（レプトジェネシス）のボルツマン方程式
# z = M₁/T。N₁ の数 N と B−L の数 N_BL（どちらも「相対論的な N₁ 1 個あたり」で規格化、N_eq(z→0) = 3/4）
#   dN/dz    = −D (N − N_eq)
#   dN_BL/dz = −ε D (N − N_eq) − W N_BL
#   D = K z K₁(z)/K₂(z)、W = (1/4) K z³ K₁(z)、N_eq = (3/8) z² K₂(z)
# η_B = 0.96 × 10⁻² × |N_BL(∞)|（スファレロンの変換とエントロピーの希釈）
import numpy as np
def Kn(n,z):
    t=np.linspace(0,12,4001); f=np.exp(-z*np.cosh(t))*np.cosh(n*t); return np.trapezoid(f,t)
def solve(K,eps=1.0,thermal=True):
    zs=np.logspace(-2,np.log10(60),6000); N=0.75 if thermal else 0.0; NBL=0.0
    for i in range(len(zs)-1):
        z=zs[i]; dz=zs[i+1]-z
        k1,k2=Kn(1,z),Kn(2,z); D=K*z*k1/k2; W=0.25*K*z**3*k1; Neq=0.375*z*z*k2
        # 陰的に（硬い方程式）
        Nn=(N+dz*D*Neq)/(1+dz*D)
        NBL=(NBL-eps*dz*D*(Nn-Neq))/(1+dz*W)
        N=Nn
    return NBL
print("効率 κ = −N_BL/(ε·3/4)（熱的な初期値）とウォッシュアウト K = m̃₁ / 1.08 meV")
res={}
for K in [0.1,1,3,8,10,30,100]:
    k=-solve(K)/0.75; res[K]=k; print(f"  K = {K:6.1f}: κ = {k:.4f}（Buchmüller–Di Bari–Plümacher の当てはめ式 {2/((2+4*K**0.13*np.exp(-2.5/K))*K)*(1-np.exp(-(2+4*K**0.13*np.exp(-2.5/K))*K/2)):.4f}）")
etaB=6.1e-10
msol=8.6e-3; matm=50e-3; mstar=1.08e-3; v=174.0
K=msol/mstar; kap=-solve(K)/0.75
eps_need=etaB/(0.96e-2*0.75*kap)
M1=eps_need*16*np.pi*v**2/(3*matm*1e-9)
print(f"\nm̃₁ = √Δm²_sol = 8.6 meV → K = {K:.1f}、κ = {kap:.4f}")
print(f"観測 η_B = 6.1e-10 に必要な CP の非対称 ε₁ = {eps_need:.1e}")
print(f"デビッドソン–イバラの上限 ε₁ ≤ (3/16π) M₁ m_atm / v² から、M₁ ≥ {M1:.1e} GeV")
print("（75 のシーソーの M ~ 10¹⁵ GeV とは別の、もっとも軽い右巻きニュートリノの下限）")
eps1=etaB/(0.96e-2*0.75*1.0); print(f"いちばん効率のよい場合（κ ≈ 1、K ≪ 1）でも ε₁ = {eps1:.1e}、M₁ ≥ {eps1*16*np.pi*v**2/(3*matm*1e-9):.1e} GeV（文献の下限 約 4 × 10⁸〜10⁹ GeV）")
