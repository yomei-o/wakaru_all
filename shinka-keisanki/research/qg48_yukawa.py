# 定数を縛る (2)：(a) トップの湯川結合は「高いエネルギーで何でもよい」のに低いエネルギーで一点に集まる（準固定点）
#                 (b) 大統一で y_b = y_τ なら、低いエネルギーで m_b/m_τ はいくつになるか
import numpy as np
k=1/(16*np.pi**2); mt=172.69; v=246.22
g0=np.array([0.3583,0.6478,1.1666])  # g', g2, g3 at m_t (SM, MS-bar)
def sm_beta(x):
    gp,g2,g3,yt,lnR=x
    return k*np.array([41/6*gp**3,-19/6*g2**3,-7*g3**3,
        yt*(4.5*yt**2-8*g3**2-2.25*g2**2-17/12*gp**2),
        -1.5*yt**2-8*g3**2+10/3*gp**2])
def mssm_beta(x):   # g1 は GUT 規格化 g1 = √(5/3) g'
    gp,g2,g3,yt,lnR=x; g1=np.sqrt(5/3)*gp
    dgp=33/5*g1**3/np.sqrt(5/3)
    return k*np.array([dgp,1*g2**3,-3*g3**3,
        yt*(6*yt**2-16/3*g3**2-3*g2**2-13/15*g1**2),
        yt**2-16/3*g3**2+4/3*g1**2])
def rk(f,x,t0,t1,n=3000):
    dt=(t1-t0)/n
    for i in range(n):
        k1=f(x);k2=f(x+dt/2*k1);k3=f(x+dt/2*k2);k4=f(x+dt*k3); x=x+dt/6*(k1+2*k2+2*k3+k4)
    return x
def gauge_at(mu,susy=False,MS=1e3):
    x=np.array([*g0,0.9369,0.])
    if not susy or mu<=MS: return rk(sm_beta,x,0,np.log(mu/mt))
    x=rk(sm_beta,x,0,np.log(MS/mt)); return rk(mssm_beta,x,np.log(MS/mt),np.log(mu/mt))
print("(a) トップの湯川結合：高いエネルギー M で y_t をばらばらに決めて、m_t まで下ろす（標準模型、1 ループ）")
MPl=1.22e19
for M,lab in [(MPl,"M_Pl"),(2e16,"2e16 GeV")]:
    gM=gauge_at(M)[:3]; res=[]
    for y0 in [0.5,1,2,3,5,10]:
        x=rk(sm_beta,np.array([*gM,y0,0.]),np.log(M/mt),0); res.append(x[3])
    print(f"  M = {lab}: y_t(M) = 0.5, 1, 2, 3, 5, 10 → y_t(m_t) = " + ", ".join(f"{r:.3f}" for r in res) + f"（m_t ≈ y v/√2 = {res[-1]*v/np.sqrt(2):.0f} GeV に集まる）")
print(f"  測定：y_t(m_t) = 0.937（m_t の走る質量 {0.9369*v/np.sqrt(2):.0f} GeV）。準固定点の約 {0.9369/res[-1]*100:.0f}%")
print("\n(b) 大統一の点で y_b = y_τ（SU(5) では b と τ が同じ組）としたときの、m_t での比 R = y_b/y_τ")
alpha_s_mt=g0[2]**2/(4*np.pi); 
def alpha_s(mu, a0=alpha_s_mt, m0=mt, nf=5):
    b0=11-2*nf/3; return a0/(1+a0*b0/(2*np.pi)*np.log(mu/m0))
mb_target=4.18
# m_b(m_b) = m_b(m_t)·[α_s(m_b)/α_s(m_t)]^(12/23) を m_b について自己無撞着に解く
for susy,lab,MG in [(False,"標準模型（M_G = 1e14）",1e14),(False,"標準模型（M_G = 1e16）",1e16),(True,"超対称 1 TeV、tanβ ≈ 10（M_G = 2e16）",2e16)]:
    gM=gauge_at(MG,susy)
    # y_t at MG: 測定値から上げたもの（超対称でも tanβ≈10 なら sinβ≈1 で同じ）
    x=np.array([*gM[:4],0.])
    if susy:
        x=rk(mssm_beta,x,np.log(MG/mt),np.log(1e3/mt)); x=rk(sm_beta,x,np.log(1e3/mt),0)
    else:
        x=rk(sm_beta,x,np.log(MG/mt),0)
    R=np.exp(x[4]); mtau_mt=1.777*0.985
    mb=4.0
    for _ in range(50):
        mb=R*mtau_mt*(alpha_s(mb)/alpha_s(mt))**(12/23)
    print(f"  {lab}: R(m_t) = {R:.3f}、予言 m_b(m_b) = {mb:.2f} GeV、m_b/m_τ = {mb/1.777:.2f}（測定 4.18、比 2.35）")
print("\n(c) 超対称で tanβ を変える（y_t の超対称での値 = y_t(SM)/sinβ が大きいほど、b の比を引き下げる。y_b, y_τ 自身の効果は無視するので tanβ ≤ 10）")
MG=2e16
for tb in [1.3,1.5,2,3,5,10]:
    sb=tb/np.sqrt(1+tb*tb)
    x=gauge_at(1e3,False); x=np.array([*x[:3],x[3]/sb,0.])
    xs=rk(mssm_beta,x.copy(),np.log(1e3/mt),np.log(MG/mt))
    if not np.isfinite(xs[3]) or xs[3]>3.5:
        print(f"  tanβ = {tb}: y_t が大統一の点までに発散（y_t(M_G) = {xs[3]:.2f}）"); continue
    # 上で y_b = y_τ（lnR = 0）を置き直して下ろす
    xd=np.array([*xs[:4],0.]); xd=rk(mssm_beta,xd,np.log(MG/mt),np.log(1e3/mt)); xd=rk(sm_beta,np.array([*xd[:3],xd[3]*sb,xd[4]]),np.log(1e3/mt),0)
    R=np.exp(xd[4]); mb=4.0
    for _ in range(50): mb=R*1.777*0.985*(alpha_s(mb)/alpha_s(mt))**(12/23)
    print(f"  tanβ = {tb}: y_t(M_G) = {xs[3]:.2f}、予言 m_b(m_b) = {mb:.2f} GeV")
