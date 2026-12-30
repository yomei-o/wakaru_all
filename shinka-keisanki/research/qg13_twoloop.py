# 2 ループの走り（ゲージ部分のみ、湯川は無視）と、超対称のしきい値 M_S
# dα_i⁻¹/dt = −b_i/2π − Σ_j b_ij α_j /(8π²)、t = ln μ。M_S までは標準模型、上は MSSM。
# α_em(M_Z)、sin²θ_W から α1, α2 を決め、統一（α1 = α2 の点で α3 も一致）を要求して α_s(M_Z) を予言する
import numpy as np
MZ=91.1876; aem=127.95; s2=0.23122; as_meas=0.1180; das=0.0009
bS=np.array([41/10,-19/6,-7]); BS=np.array([[199/50,27/10,44/5],[9/10,35/6,12],[11/10,9/2,-26]])
bM=np.array([33/5,1,-3]);      BM=np.array([[199/25,27/5,88/5],[9/5,25,24],[11/5,9,14]])
def run(ainv,t0,t1,b,B,loops,n=2000):
    h=(t1-t0)/n; a=ainv.copy()
    def f(a): return -b/(2*np.pi)-(B@(1/a))/(8*np.pi**2)*(loops==2)
    for _ in range(n):
        k1=f(a);k2=f(a+h/2*k1);k3=f(a+h/2*k2);k4=f(a+h*k3); a=a+h/6*(k1+2*k2+2*k3+k4)
    return a
def mismatch(a3inv,MS,loops):
    a=np.array([0.6*(1-s2)*aem,s2*aem,a3inv]); tz=np.log(MZ); ts=np.log(max(MS,MZ))
    a=run(a,tz,ts,bS,BS,loops,400)
    # MSSM で α1 = α2 になるまで走らせる
    lo,hi=ts,np.log(1e19)
    for _ in range(60):
        mid=(lo+hi)/2; am=run(a,ts,mid,bM,BM,loops,300)
        if am[0]-am[1]>0: lo=mid
        else: hi=mid
    am=run(a,ts,lo,bM,BM,loops,300); return am[2]-am[1],np.exp(lo),1/am[1]
def predict(MS,loops):
    lo,hi=5.0,12.0
    for _ in range(50):
        mid=(lo+hi)/2; d=mismatch(mid,MS,loops)[0]
        if d>0: hi=mid
        else: lo=mid
    d,MG,aG=mismatch(lo,MS,loops); return 1/lo,MG,aG
print(f"測定 α_s(M_Z) = {as_meas} ± {das}")
print(f"{'':>14} {'M_S':>9} {'予言 α_s':>9} {'ずれ/誤差':>9} {'M_GUT':>10} {'α_GUT⁻¹':>8}")
for loops in [1,2]:
    for MS in [MZ,1e3,3e3,1e4,1e5]:
        a,MG,aG=predict(MS,loops)
        print(f"{loops} ループ {'':>6} {MS:9.0e} {a:9.4f} {(a-as_meas)/das:9.1f} {MG:10.2e} {1/aG:8.2f}",flush=True)
