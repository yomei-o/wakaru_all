# ヒッグスの自己結合 λ をプランク質量まで走らせる（標準模型、1 ループ）
# V = λ|H|⁴、m_h² = 2λv²。λ < 0 になると、遠くにもっと深い谷がある（真空が準安定）
import numpy as np
mt=172.7
def beta(s):
    lam,yt,g1,g2,g3=s; k=1/(16*np.pi**2); gp2=0.6*g1**2
    bl=24*lam**2-6*yt**4+12*lam*yt**2-3*lam*(3*g2**2+gp2)+3/8*(2*g2**4+(g2**2+gp2)**2)
    by=yt*(4.5*yt**2-8*g3**2-9/4*g2**2-17/20*g1**2)
    return k*np.array([bl,by,41/10*g1**3,-19/6*g2**3,-7*g3**3])
def run(lam0=0.1259,yt0=0.9369,g30=1.1666,n=8000,tmax=np.log(2.4e18/mt)):
    s=np.array([lam0,yt0,0.4626,0.6477,g30]); h=tmax/n; out=[(0.0,s.copy())]
    for i in range(n):
        k1=beta(s);k2=beta(s+h/2*k1);k3=beta(s+h/2*k2);k4=beta(s+h*k3); s=s+h/6*(k1+2*k2+2*k3+k4)
        out.append(((i+1)*h,s.copy()))
    return out
def summary(out):
    t=np.array([o[0] for o in out]); lam=np.array([o[1][0] for o in out]); mu=mt*np.exp(t)
    neg=np.where(lam<0)[0]; i=np.argmin(lam)
    return (mu[neg[0]] if len(neg) else None), lam[i], mu[i], lam[-1]
print("1 ループ、λ(m_t)=0.1259、y_t(m_t)=0.9369（MS-bar の目安）")
for lab,yt in [("y_t −1%",0.9369*0.99),("中心",0.9369),("y_t +1%",0.9369*1.01)]:
    mu0,lmin,mumin,lpl=summary(run(yt0=yt))
    print(f"  {lab:8s}: λ < 0 になる μ = {mu0 and f'{mu0:.1e}'} GeV、最小 λ = {lmin:+.4f}（μ = {mumin:.1e}）、M_Pl で λ = {lpl:+.4f}")
# 安定に必要な y_t
lo,hi=0.85,0.9369
for _ in range(40):
    m=(lo+hi)/2
    if summary(run(yt0=m))[1]>=0: lo=m
    else: hi=m
print(f"  λ がプランクまで正のままになる上限 y_t(m_t) ≈ {lo:.4f}（中心の {100*(lo/0.9369-1):+.1f}%）")
# 準安定の寿命：トンネルの作用 S = 8π²/(3|λ|)。宇宙の 4 次元体積 × μ⁴ が e^S より小さければ生き延びる
_,lmin,mumin,_=summary(run())
S=8*np.pi**2/(3*abs(lmin))
TU=13.8e9*3.156e7/6.582e-25   # 宇宙年齢を GeV⁻¹ で
logN=4*np.log(mumin*TU)
print(f"トンネルの作用 S = 8π²/(3|λ_min|) = {S:.0f}、必要な目安 ln((μ T_U)⁴) = {logN:.0f} → {'準安定（宇宙年齢より十分長生き）' if S>logN else '不安定'}")
print(f"  準安定でいられる |λ_min| の上限 ≈ 8π²/(3·{logN:.0f}) = {8*np.pi**2/(3*logN):.4f}")
np.save("qg17_out.npy",np.array([[o[0],o[1][0]] for o in run()]))
lo,hi=0.9369,0.98
for _ in range(40):
    m=(lo+hi)/2
    if abs(summary(run(yt0=m))[1])<=8*np.pi**2/(3*logN): lo=m
    else: hi=m
print(f"  不安定（宇宙年齢内に崩壊）になる y_t(m_t) の下限 ≈ {lo:.4f}（中心の {100*(lo/0.9369-1):+.1f}%）")
