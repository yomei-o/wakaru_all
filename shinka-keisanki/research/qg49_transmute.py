# なぜ重力は 10³⁸ 倍も弱いか：陽子の質量は「結合の逆数の指数」で決まる（次元転移）
# 大統一の点から α₃ を下ろし、強くなる（α₃ = 1）エネルギーを求める。1 ループ、しきい値は段々に
import numpy as np
MPl=1.22089e19; MZ=91.1876
steps_susy=[(1e3,-3),(172.69,-7),(4.18,-23/3),(1.27,-25/3),(0.0,-9)]   # (下の端、その区間の b₃)。区間は上から
def run_down(aG_inv,MG,susy=True):
    a=aG_inv; mu=MG
    seg=steps_susy if susy else steps_susy[1:]
    for lo,b in seg:
        # α⁻¹(μ') = α⁻¹(μ) − b/(2π) ln(μ'/μ)。α⁻¹ = 1 になる点を探す
        mu1=mu*np.exp((1-a)*2*np.pi/(-b)) if b!=0 else 0
        if lo>0 and mu1<lo:
            a=a-b/(2*np.pi)*np.log(lo/mu); mu=lo; continue
        if lo>0 and mu1>=lo: return mu1
        return mu1
    return mu
# 測定から：α₃⁻¹(M_Z) = 8.47 を上げて、M_G = 2e16 での値（超対称 1 TeV）
def up(a,mu0,mu1,b): return a-b/(2*np.pi)*np.log(mu1/mu0)
a=8.47; a=up(a,MZ,172.69,-23/3); a=up(a,172.69,1e3,-7); aG=up(a,1e3,2e16,-3)
print(f"測定から上げた α₃⁻¹(2e16, 超対称) = {aG:.2f}")
mu1=run_down(aG,2e16)
print(f"それを下ろして α₃ = 1 になるエネルギー：{mu1:.3f} GeV（陽子の質量 0.938 GeV の目安）")
print("\nα_G⁻¹ を変えると、陽子の質量の目安はどう変わるか（M_G = 2e16、超対称）")
rows=[]
for d in [-3,-2,-1,0,1,2,3]:
    m=run_down(aG+d,2e16); rows.append((aG+d,m))
    print(f"  α_G⁻¹ = {aG+d:5.2f}: {m:.3e} GeV、(m/M_Pl)² = {(m/MPl)**2:.1e}")
r=rows[4][1]/rows[3][1]; print(f"  α_G⁻¹ が 1 増えるごとに ×{r:.3f}（低いところの b₃ = −9 なら e^(−2π/9) = {np.exp(-2*np.pi/9):.3f}）")
print(f"\n重力と電磁気の強さの比（陽子 2 個）：G m_p²/(ħc α) = {(0.938/MPl)**2*137.036:.2e}")
print(f"陽子の質量 / プランク質量 = {0.938/MPl:.2e} = e^(−{np.log(MPl/0.938):.1f})。指数の中は 2π α_G⁻¹ × (1/|b| の平均) の程度で、α_G⁻¹ ≈ {aG:.0f} から")
print(f"ビットで言えば log₂(M_Pl/m_p) = {np.log2(MPl/0.938):.1f} ビット")
