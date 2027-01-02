# 宇宙の「学習率のノイズ」とヒッグスの谷：インフレーション中のヒッグスは H/2π のノイズで揺すられる
# 有効ポテンシャル V = ½(12ξH²)h² + ¼λh⁴（λ < 0：準安定、72 を参照）。単位 H = 1
import numpy as np
rng=np.random.default_rng(7)
N=60
print("(1) 曲率との結合がない（ξ = 0）と：ヒッグスはランダムウォーク、h_rms = H√N/(2π)")
for lab,H in [("スタロビンスキー（83）",1.37e13),("r = 0.036 の上限",6.1e13)]:
    print(f"    {lab}: H = {H:.2e} GeV → h_rms = {H*np.sqrt(N)/(2*np.pi):.2e} GeV（不安定になる場所 ~1e10 GeV（文献の 2 ループ）、72 の 1 ループでは 8.7e7 GeV）")
print("\n(2) ξRh²（R = 12H²）を入れると、谷の壁の高さ V_b = 36ξ²H⁴/|λ|。定常分布 P ∝ exp(−8π²V/(3H⁴)) で、越える確率 ~ exp(−96π²ξ²/|λ|)")
print("    e^(3N) 個の地平線のどれも越えない条件：96π²ξ²/|λ| > 3N → ξ > √(3N|λ|/(96π²))")
for lam in [-0.013,-0.034]:
    xi=np.sqrt(3*N*abs(lam)/(96*np.pi**2))
    print(f"    λ = {lam}: ξ_min = {xi:.3f}。共形結合 ξ = 1/6 = 0.167 では指数 {96*np.pi**2/36/abs(lam):.0f}（> 3N = {3*N}）")
print("\n(3) 数値（確率微分方程式、e-fold 時間、20 万個の地平線）：dh/dN = −V'/(3H²) + ノイズ/(2π)")
M=200000; dN=0.01
for lam in [-0.013]:
    for xi in [0.0,0.005,0.01,0.015,0.02,0.03]:
        m2=12*xi
        hb=np.sqrt(m2/abs(lam)) if xi>0 else 0.0
        h=np.zeros(M); esc=np.zeros(M,bool)
        lim=max(3*hb,1.0) if xi>0 else 1e9
        for s in range(int(N/dN)):
            h+=(-(m2*h+lam*h**3)/3)*dN + np.sqrt(dN)/(2*np.pi)*rng.normal(size=M)
            out=np.abs(h)>lim; esc|=out; h[out]=0.0
        pred=np.exp(-96*np.pi**2*xi**2/abs(lam)) if xi>0 else 1
        print(f"    λ = {lam}, ξ = {xi:5.3f}: 壁 h_b = {hb:6.2f}H、越えた地平線の割合 {esc.mean():.2e}（指数の目安 e^(−96π²ξ²/|λ|) = {pred:.1e}）",flush=True)
print("\n学習の言葉では：H = ノイズの温度（学習率）、ξRh² = ノイズに比例する重み減衰。ノイズが大きいほど強い正則化が要る。")
