# 予想 C の試し：宇宙の摩擦 r = 3tH は 3 に張りつくか。ΛCDM と、DESI 型の変化する暗黒エネルギー（w0, wa）で比べる
# 注意：w0, wa, Ωm は記憶による目安（DESI 2025 DR2 + CMB + 超新星のおおよその値）
import numpy as np
Or=9.1e-5
def model(Om,w0,wa,amax=30):
    a=np.logspace(-10,np.log10(amax),400001)
    # 暗黒エネルギー密度 ∝ a^{-3(1+w0+wa)} exp(-3 wa (1-a))
    OL=1-Om-Or
    rde=OL*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a))
    E=np.sqrt(Or/a**4+Om/a**3+rde)
    dt=1/(a*E)  # H0 = 1 単位の dt/da
    t=np.concatenate([[0],np.cumsum(0.5*(dt[1:]+dt[:-1])*np.diff(a))])+a[0]**2/(2*np.sqrt(Or))
    r=3*t*E
    return a,t,r
for lab,(Om,w0,wa) in {"ΛCDM":(0.315,-1,0),"DESI 型（目安）":(0.32,-0.75,-0.85),"DESI 型（弱め）":(0.31,-0.85,-0.55)}.items():
    a,t,r=model(Om,w0,wa)
    i0=np.searchsorted(a,1.0); r0=r[i0]
    cross=a[np.where((r[1:]>3)&(r[:-1]<=3))[0]]
    rmax=r.max(); amx=a[r.argmax()]
    print(f"  {lab:12s}: t0H0 = {t[i0]*1:.3f}、今の r = {r0:.3f}、r = 3 を越える a = {cross[0] if len(cross) else float('nan'):.3f}、"
          f"a ≤ 30 での最大 r = {rmax:.3f}（a = {amx:.2f}）、a = 30 での r = {r[-1]:.3f}")
print("  ΛCDM：r は 3 を越えて増え続ける（指数膨張で tH → ∞）。DESI 型：暗黒エネルギーが薄まり、r は 3 のあたりで止まって戻るか")
print("\n(2) 記憶による DESI DR2 の組み合わせ（w0, wa, Ωm はおおよそ）で、未来の最大の r（a ≤ 30）")
for lab,(Om,w0,wa) in {"+CMB+Pantheon+":(0.311,-0.84,-0.57),"+CMB+Union3":(0.328,-0.67,-1.05),"+CMB+DESY5":(0.319,-0.75,-0.86)}.items():
    a,t,r=model(Om,w0,wa); print(f"  {lab:16s}: 最大 r = {r.max():.3f}（a = {a[r.argmax()]:.2f}）、t0H0 = {t[np.searchsorted(a,1.0)]:.3f}")
print("\n(3) w0–wa 平面で、未来の最大 r（Ωm = 0.315）。3 の線がどこを通るか")
W0=np.linspace(-1.0,-0.6,9); WA=np.linspace(-1.2,0.0,7)
print("       wa: "+" ".join(f"{x:6.2f}" for x in WA))
grid=[]
for w0 in W0:
    row=[model(0.315,w0,wa,amax=30)[2].max() for wa in WA]; grid.append(row)
    print(f"  w0 = {w0:5.2f}: "+" ".join(f"{x:6.2f}" for x in row),flush=True)
np.save("ml12_grid.npy",np.array(grid))
