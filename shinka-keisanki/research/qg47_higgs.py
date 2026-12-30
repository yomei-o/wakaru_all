# ヒッグスの質量は「計算機が壊れない」条件でどこまで縛られるか（1 ループの走り）
# 出発点（μ = m_t = 172.69 GeV、MS-bar、Buttazzo ら 2013 の値）：g' = 0.3583, g2 = 0.6478, g3 = 1.1666, y_t = 0.9369, λ = 0.1259（m_H = 125.1）
import numpy as np
mt=172.69; MPl=1.22e19
def beta(x):
    gp,g2,g3,yt,lam=x; k=1/(16*np.pi**2)
    return k*np.array([41/6*gp**3,-19/6*g2**3,-7*g3**3,
        yt*(4.5*yt**2-8*g3**2-2.25*g2**2-17/12*gp**2),
        24*lam**2-6*yt**4+3/8*(2*g2**4+(g2**2+gp**2)**2)+lam*(12*yt**2-9*g2**2-3*gp**2)])
def run(lam0,yt0=0.9369,tmax=np.log(MPl/mt),n=4000):
    x=np.array([0.3583,0.6478,1.1666,yt0,lam0]); dt=tmax/n; out=[(0,lam0)]
    for i in range(n):
        k1=beta(x);k2=beta(x+dt/2*k1);k3=beta(x+dt/2*k2);k4=beta(x+dt*k3); x=x+dt/6*(k1+2*k2+2*k3+k4)
        out.append(((i+1)*dt,x[4]))
        if x[4]>4*np.pi or not np.isfinite(x[4]): return np.array(out),"landau"
    return np.array(out),"ok"
mh0=125.1; lam_of=lambda mh:0.1259*(mh/mh0)**2
o,_=run(lam_of(mh0)); t=o[:,0]; l=o[:,1]
i=np.argmax(l<0); mu0=mt*np.exp(t[i]) if (l<0).any() else None
print(f"(1) 測定値 m_H = 125.1、m_t = 172.69：λ が負になる μ = {mu0:.2e} GeV、λ の最小 {l.min():.4f}（μ = {mt*np.exp(t[np.argmin(l)]):.1e}）、M_Pl で {l[-1]:.4f}")
print("\n(2) m_H を変えて、λ が M_Pl まで 0 < λ < 4π を保つか")
res=[]
for mh in np.arange(100,200.1,5):
    o,st=run(lam_of(mh)); mn=o[:,1].min()
    if st=="landau": s=f"λ が発散（μ = {mt*np.exp(o[-1,0]):.1e}）"
    elif mn<0: s=f"λ < 0 になる（μ = {mt*np.exp(o[np.argmax(o[:,1]<0),0]):.1e}）"
    else: s="M_Pl まで安全"
    res.append((mh,s)); print(f"  m_H = {mh:5.1f}: {s}")
def edge(f,a,b):
    for _ in range(40):
        m=(a+b)/2
        if f(m): b=m
        else: a=m
    return (a+b)/2
lo=edge(lambda mh: run(lam_of(mh))[0][:,1].min()>=0,110,160)
hi=edge(lambda mh: run(lam_of(mh))[1]=="landau",150,250)
print(f"\n  安全な窓：{lo:.1f} < m_H < {hi:.1f} GeV（1 ループ、m_t = 172.69）。測定 125.1 は下の端から {lo-125.1:.1f} GeV 下")
print("\n(3) トップの質量への敏感さ（y_t ∝ m_t）")
for mtx in [170.0,171.0,172.69,174.0]:
    yt0=0.9369*mtx/172.69
    lo2=edge(lambda mh: run(lam_of(mh),yt0)[0][:,1].min()>=0,100,170)
    print(f"  m_t = {mtx}: 安定の下限 m_H > {lo2:.1f}")
np.save("qg47_curve.npy",o)
print("\n(4) 『プランク質量で λ = 0』を条件にすると（シャポシュニコフ–ヴェッテリッヒ 2010 の条件）")
def lam_end(mh,yt0=0.9369):
    o,_=run(lam_of(mh),yt0); return o[-1,1]
mh_c=edge(lambda mh: lam_end(mh)>=0,120,160)
x=np.array([0.3583,0.6478,1.1666,0.9369,lam_of(mh_c)]); n=4000; dt=np.log(MPl/mt)/n
for i in range(n):
    k1=beta(x);k2=beta(x+dt/2*k1);k3=beta(x+dt/2*k2);k4=beta(x+dt*k3); x=x+dt/6*(k1+2*k2+2*k3+k4)
print(f"  1 ループ：λ(M_Pl) = 0 になる m_H = {mh_c:.1f} GeV、そのとき β_λ(M_Pl) = {beta(x)[4]:.2e}（ほぼ 0：λ が平らに M_Pl に着く）")
for mtx in [170.0,171.0]:
    print(f"  m_t = {mtx}: {edge(lambda mh: lam_end(mh,0.9369*mtx/172.69)>=0,110,160):.1f} GeV")
print("\n(5) 準安定：λ < 0 の谷へ、宇宙の年齢のあいだに抜ける確率 ~ (μ T_U)⁴ e^(−8π²/(3|λ|))")
o,_=run(lam_of(125.1)); lmin=o[:,1].min(); mu=mt*np.exp(o[np.argmin(o[:,1]),0])
TU=13.8e9*3.156e7/6.582e-25   # GeV⁻¹
S=8*np.pi**2/(3*abs(lmin)); L4=4*np.log(mu*TU)
print(f"  λ_min = {lmin:.4f}（μ = {mu:.1e}）：8π²/(3|λ|) = {S:.0f}、4 ln(μ T_U) = {L4:.0f}、確率 ~ e^(−{S-L4:.0f})")
print(f"  安定と準安定の境目 |λ| = 8π²/(3·4 ln(μT_U)) = {8*np.pi**2/(3*L4):.3f}")
