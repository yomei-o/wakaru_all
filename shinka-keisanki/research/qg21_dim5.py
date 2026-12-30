# 次元 5 の陽子崩壊 p → K⁺ν̄（最小の超対称 SU(5)）
# (1) 色つきヒッグス三重項の質量 M_HC を測定値から決める：c = (−1, 3, −2) の組み合わせでは X ボソンと Σ が消え、
#     c·α⁻¹(μ0) = (12/5)/(2π) ln(M_HC/μ0)（1 ループの整合）。走りは㉞と同じ 2 ループ（M_S まで SM、上は MSSM）
# (2) 寿命は Kuwahara（PoS KMI2013, 式 2.4、ヒッグシーノ質量 = M_S）の近似式
#     τ ≈ 4.0e35 年 × sin⁴2β × (M_S/100 TeV)² × (M_HC/1e16 GeV)²（A_R = 0.1 の規格）
import numpy as np
src=open('qg13_twoloop.py',encoding='utf-8').read().split('print(f"測定')[0]; exec(src)
c=np.array([-1,3,-2])
print("係数の確かめ：c·b(MSSM) =",c@bM," c·b(SM) =",c@bS," c·Δb(三重項対 2/5,0,1) =",c@np.array([2/5,0,1]),
      " c·Δb(X: −10,−6,−4) =",c@np.array([-10,-6,-4])," c·Δb(Σ8+Σ3: 0,2,3) =",c@np.array([0,2,3]))
def MHC(MS,as_=as_meas,loops=2,mu0=1e16):
    a=np.array([0.6*(1-s2)*aem,s2*aem,1/as_]); tz=np.log(MZ); ts=np.log(max(MS,MZ))
    a=run(a,tz,ts,bS,BS,loops,400); a=run(a,ts,np.log(mu0),bM,BM,loops,400)
    return mu0*np.exp(2*np.pi*(c@a)/(12/5))
def hmy(MS,as_=as_meas):  # 1 ループの閉じた式
    a=np.array([0.6*(1-s2)*aem,s2*aem,1/as_])
    return MZ*np.exp((2*np.pi*(c@a)+2*np.log(max(MS,MZ)/MZ))/(12/5))
SK=5.9e33; HK=2.5e34
def tau(MS,MH,tb):
    s=2*tb/(1+tb**2); return 4.0e35*s**4*(MS/1e5)**2*(MH/1e16)**2
print(f"\n{'M_S':>8} {'M_HC 1ループ式':>14} {'M_HC 2ループ':>12} {'α_s±1σ の幅':>22} | τ(年) tanβ=2, 3, 5, 10")
for MS in [1e3,1e4,3e4,1e5,3e5,1e6]:
    m1=hmy(MS); m2=MHC(MS); lo=MHC(MS,as_meas+das); hi=MHC(MS,as_meas-das)
    print(f"{MS:8.0e} {m1:14.2e} {m2:12.2e} {lo:10.2e}〜{hi:9.2e} | "+"  ".join(f"{tau(MS,m2,tb):.1e}" for tb in [2,3,5,10]))
print("\nτ ∝ M_S² M_HC²、1 ループでは M_HC ∝ M_S^(5/6) なので τ ∝ M_S^(11/3)。2 ループでの局所的な傾き：")
for MS in [1e4,1e5]:
    k=np.log(MHC(MS*1.1)/MHC(MS))/np.log(1.1); print(f"  M_S={MS:.0e}: d ln M_HC/d ln M_S = {k:.3f}（1 ループ 0.833）, τ の指数 {2+2*k:.3f}")
print(f"\nSuper-K 下限 {SK:.1e} 年、ハイパーカミオカンデの到達 {HK:.1e} 年（いずれも会議録の値）に届く M_S：")
for tb in [2,3,5,10,30]:
    def solve(T):
        lo,hi=np.log(1e2),np.log(1e8)
        for _ in range(60):
            m=(lo+hi)/2; v=tau(np.exp(m),MHC(np.exp(m)),tb)
            if v<T: lo=m
            else: hi=m
        return np.exp(lo)
    print(f"  tanβ={tb:>2}: τ = SK 下限 ⇒ M_S ≈ {solve(SK):.1e} GeV、τ = HK 到達 ⇒ M_S ≈ {solve(HK):.1e} GeV")
print("\n参考：M_S = 1 TeV, tanβ = 10 で τ ≈ %.1e 年（低い超対称は大きく否定される）"%tau(1e3,MHC(1e3),10))
