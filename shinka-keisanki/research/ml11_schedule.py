# c·t = 一定 は「最適な学習率スケジュール」か
# 確率的勾配降下（ノイズのある 2 次の谷 f = ½k w²、勾配のノイズ σ）を、学習率 η_t = a / t^α で回す。
# ロビンス–モンロー条件：Σ η = ∞（どこまでも届く）、Σ η² < ∞（ノイズが溜まりきらない）→ 1/2 < α ≤ 1
import numpy as np
rng=np.random.default_rng(13)
k=1.0; sig=1.0; T=200000; R=400
ts=np.unique(np.logspace(1,np.log10(T),40).astype(int))
def run(alpha,a):
    w=np.full(R,5.0); out=[]; j=0
    for t in range(1,T+1):
        g=k*w+sig*rng.normal(size=R); w-=a/t**alpha*g
        if j<len(ts) and t==ts[j]: out.append(np.mean(w**2)); j+=1
    return np.array(out)
print("(1) 学習率の落とし方 α と、最後の誤差 ⟨w²⟩ の減り方 t^(−β)（最良は β = 1）")
res={}
for alpha in [0.3,0.5,0.7,0.9,1.0,1.2,1.5]:
    e=run(alpha,1.0); res[alpha]=e
    sel=ts>T/100; beta=-np.polyfit(np.log(ts[sel]),np.log(e[sel]),1)[0]
    S1=sum(1/t**alpha for t in range(1,T+1)); S2=sum(1/t**(2*alpha) for t in range(1,T+1))
    print(f"  α = {alpha:3.1f}: 誤差 ∝ t^−{beta:.3f}、最後の ⟨w²⟩ = {e[-1]:.2e}、Ση = {S1:9.1f}、Ση² = {S2:6.2f}",flush=True)
print("(2) α = 1 での係数 a（a·k > 1/2 で 1/t、その下は遅い）")
for a in [0.25,0.5,1.0,2.0]:
    e=run(1.0,a); sel=ts>T/100; beta=-np.polyfit(np.log(ts[sel]),np.log(e[sel]),1)[0]
    th=min(1,2*a*k)
    print(f"  a = {a:4.2f}: 誤差 ∝ t^−{beta:.3f}（理論 min(1, 2ak) = {th:.2f}）、t·⟨w²⟩ = {ts[-1]*e[-1]:.3f}（最良の漸近 σ²a²/(2ak−1) = {sig**2*a**2/(2*a*k-1) if 2*a*k>1 else float('inf'):.3f}）",flush=True)
print("(3) 宇宙の言葉：1 更新で光が進む距離 c ∝ t^−α。共動距離で届く範囲 ∫c dt（地平線）")
for alpha in [0.5,1.0,1.5]:
    if alpha==1: print(f"  α = 1.0（c·t = 一定）: ∫c dt = ln t → 無限（地平線なし、ぎりぎり）")
    elif alpha<1: print(f"  α = {alpha}: ∫c dt ∝ t^{1-alpha:.1f} → 無限（地平線なし、ただしノイズ Σc² も無限）")
    else: print(f"  α = {alpha}: ∫c dt は有限（地平線がある：遠くのことは永遠に学べない）")
np.save("ml11_res.npy",np.array([res[a] for a in [0.5,0.7,1.0,1.5]])); np.save("ml11_ts.npy",ts)
print("(4) 初期の側：共形時間（光の更新回数）η = ∫dt/a。a ∝ t^p なら p < 1 で過去の η は有限（地平線問題）、p = 1 で ln t（過去に無限）")
H0=67.4/3.0857e19; Om=0.315; Or=9.1e-5; OL=1-Om-Or
a=np.logspace(-12,0,200001); Ha=H0*np.sqrt(Or/a**4+Om/a**3+OL)
deta=1/(a**2*Ha); eta=np.concatenate([[0],np.cumsum(0.5*(deta[1:]+deta[:-1])*np.diff(a))])
arec=1/1090; er=np.interp(arec,a,eta); e0=eta[-1]
print(f"  ΛCDM：今日の共形時間 η0 = {e0*H0:.3f}/H0、再結合 η_rec = {er*H0:.4f}/H0。再結合の地平線が空に張る角度 ≈ {np.degrees(er/(e0-er)):.2f}°、"
      f"空全体にある因果的に切れた領域の数 ≈ {4*np.pi/(er/(e0-er))**2:.0f}（地平線問題）")
print("  a ∝ t（c·t = 一定 の共形な見方）：η = ln t/t₀ は過去に向かって発散。再結合より前にも無限回の光の更新があり、空全体がつながる")
