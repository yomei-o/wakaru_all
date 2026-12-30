# 物理の LOD：大きさ（エネルギー）ごとに計算方法を変えないと破綻する
import numpy as np
from numpy import trapezoid as tz
print("(1) 古典の方法を小さい波長に使うと破綻する：黒体放射（T = 5800 K、太陽の表面）")
h=6.626e-34; c=2.998e8; k=1.381e-23; T=5800
nu=np.geomspace(1e11,3e16,4000)
pl=8*np.pi*h*nu**3/c**3/np.expm1(h*nu/(k*T)); rj=8*np.pi*nu**2*k*T/c**3
for numax in [1e13,1e14,1e15,1e16,3e16]:
    s=nu<=numax; print(f"  ν ≤ {numax:.0e} Hz まで積分：プランク {tz(pl[s],nu[s]):.3e} J/m³、古典（レイリー–ジーンズ）{tz(rj[s],nu[s]):.3e} J/m³")
print(f"  シュテファン–ボルツマン 4σT⁴/c = {4*5.670e-8*T**4/c:.3e} J/m³。古典は ν³ で発散（紫外破綻）")
print("\n(2) 低いエネルギーの方法（フェルミ理論）を高いエネルギーに使うと破綻する：νe 散乱")
GF=1.1664e-5  # GeV⁻²
for rs in [1,10,100,300,600,1000]:
    s=rs**2; sig=GF**2*s/np.pi; amp=GF*s/(np.sqrt(2)*np.pi)   # s 波の部分波の大きさの目安
    print(f"  √s = {rs:5d} GeV : σ = G_F² s/π = {sig*0.3894e-27:.2e} cm²、部分波 a₀ ≈ G_F s/(√2 π) = {amp:.3f}")
print(f"  ユニタリティ |a₀| ≤ 1/2 が破れる √s ≈ {np.sqrt(np.pi/(np.sqrt(2)*GF)):.0f} GeV（規約で 300〜600 GeV）→ その前に W ボソン（80 GeV）という「詳しいモデル」に切り替わる")
print("\n(3) 量子の重力を高いエネルギーに使うと破綻する：展開の小さいパラメータ (E/M_Pl)²")
MPl=1.22e19
for E in [1e2,1e4,1e10,1e16,1e18,1e19]:
    print(f"  E = {E:.0e} GeV : (E/M_Pl)² = {(E/MPl)**2:.1e}")
print("  1 を超えると展開が意味を失う（重力は繰り込めない）→ プランクスケールでは別の計算法（弦？ 漸近的安全性？）が要る")
print("\n(4) CG・N 体計算の LOD：遠くの塊を 1 点（単極）で近似したときの誤差（バーンズ–ハット）")
rng=np.random.default_rng(0); P=rng.uniform(-0.5,0.5,(400,3)); m=np.full(400,1/400)
for d in [1,2,4,8,16,32]:
    x=np.array([d,0.3,0.1]); exact=np.sum(m/np.linalg.norm(x-P,axis=1)); mono=1/np.linalg.norm(x-(m@P)/m.sum())
    print(f"  距離 / 大きさ = {d:3d} : 相対誤差 {abs(mono-exact)/exact:.1e}")
print("  双極子は重心で消えるので、誤差は (大きさ/距離)² 以上で小さくなる。近くでは全粒子を、遠くでは 1 点を使う＝LOD")
print("\n(5) ニュートンの方法を強い重力に使うとずれる：水星の近日点の移動（一般相対論の補正 6πGM/(c²a(1−e²)) / 周回）")
GMs=1.327e20; a=5.791e10; e=0.2056; P=87.969
d=6*np.pi*GMs/(2.998e8**2*a*(1-e**2)); print(f"  1 周 {d:.3e} rad → 100 年で {d*36525/P*206265:.1f} 秒角（観測の説明できない残り 43 秒角）、展開のパラメータ GM/(c²a) = {GMs/(2.998e8**2*a):.1e}")
