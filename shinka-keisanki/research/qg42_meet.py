# 四つの換算表の「強さ」はどこで出会うか：ゲージ結合の走り（1 ループ）と、重力の強さ α_G(E) = (E/M)²
import numpy as np
MZ=91.1876; ai=np.array([59.0,29.6,8.47])   # α₁⁻¹（GUT 規格化）、α₂⁻¹、α₃⁻¹（M_Z）
bSM=np.array([41/10,-19/6,-7]); bMS=np.array([33/5,1,-3]); MS=1e3
def inv(mu,susy):
    if not susy or mu<=MS: return ai-bSM/(2*np.pi)*np.log(mu/MZ)
    a=ai-bSM/(2*np.pi)*np.log(MS/MZ); return a-bMS/(2*np.pi)*np.log(mu/MS)
MPl=1.22089e19; Mred=MPl/np.sqrt(8*np.pi)
for susy in [False,True]:
    lab="超対称（1 TeV から）" if susy else "標準模型"
    mus=np.logspace(2,19.5,3000); A=np.array([inv(m,susy) for m in mus])
    i12=np.argmin(abs(A[:,0]-A[:,1])); i23=np.argmin(abs(A[:,1]-A[:,2]))
    print(f"{lab}: α₁ = α₂ は {mus[i12]:.1e} GeV（α⁻¹ = {A[i12,0]:.1f}）、α₂ = α₃ は {mus[i23]:.1e} GeV（α⁻¹ = {A[i23,1]:.1f}）")
    for MM,ml in [(MPl,"M_Pl"),(Mred,"簡約 M_Pl")]:
        aG=(mus/MM)**2; j=np.argmin(abs(1/aG-A[:,1])); print(f"   重力 α_G = (E/{ml})² が α₂ と出会う E = {mus[j]:.1e} GeV（α⁻¹ = {1/aG[j]:.1f}）")
print("\n各エネルギーでの α⁻¹（標準模型 / 超対称）と重力")
for mu in [1e2,1e4,1e10,1e16,2e16,1e18,1e19]:
    a=inv(mu,False); b=inv(mu,True)
    print(f"  {mu:.0e} GeV: SM {a[0]:6.1f} {a[1]:6.1f} {a[2]:6.1f} | 超対称 {b[0]:6.1f} {b[1]:6.1f} {b[2]:6.1f} | 重力 (E/M_Pl)⁻² = {(MPl/mu)**2:.1e}、(E/簡約)⁻² = {(Mred/mu)**2:.1e}")
