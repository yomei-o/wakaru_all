# c·t=一定 の宇宙（R_h = ct、a ∝ t）を、既存の超新星データ Pantheon+（Brout ら 2022、公開データ）で試す
# μ = 5 log10[(1+z_hel) D_M(z_HD)] + 定数（絶対等級と H0 は定数にまとめて解析的に消す）。共分散は STAT+SYS の全行列
import numpy as np
d=np.genfromtxt("data_pp/pp.dat",names=True,dtype=None,encoding=None)
C=np.loadtxt("data_pp/cov.cov",skiprows=1).reshape(1701,1701)
sel=(d["zHD"]>0.01)
z=d["zHD"][sel]; zh=d["zHEL"][sel]; m=d["m_b_corr"][sel]; C=C[np.ix_(sel,sel)]
Ci=np.linalg.inv(C); one=np.ones(len(z))
print(f"超新星 {len(z)} 個（z > 0.01）、z の最大 {z.max():.2f}")
def DM_int(Ez):
    zz=np.linspace(0,z.max()*1.001,20001); f=1/Ez(zz)
    I=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(zz))]); return np.interp(z,zz,I)
def chi2(DM):
    mu=5*np.log10((1+zh)*DM); r=m-mu
    a=one@Ci@r; b=one@Ci@one
    return r@Ci@r-a*a/b
res={}
# ΛCDM（平坦）：Ωm を走査
best=(1e9,None)
for Om in np.linspace(0.15,0.5,141):
    c2=chi2(DM_int(lambda x:np.sqrt(Om*(1+x)**3+1-Om)))
    if c2<best[0]: best=(c2,Om)
res["ΛCDM（平坦、Ωm 最適）"]=best[0]; OmB=best[1]
# 誤差：Δχ²=1
cs=[(chi2(DM_int(lambda x:np.sqrt(Om*(1+x)**3+1-Om))),Om) for Om in np.linspace(OmB-0.05,OmB+0.05,41)]
ok=[o for c,o in cs if c<best[0]+1]
print(f"ΛCDM：Ωm = {OmB:.3f}（1σ {min(ok):.3f}〜{max(ok):.3f}）、χ² = {best[0]:.1f}")
res["R_h = ct（平坦、a ∝ t、c·t=一定）"]=chi2(np.log(1+z))
res["ミルン（空っぽ、開いた a ∝ t）"]=chi2(np.sinh(np.log(1+z)))
res["アインシュタイン–ド・ジッター（Ωm = 1）"]=chi2(DM_int(lambda x:(1+x)**1.5))
# 平坦 wCDM（w 一定）を少し
bw=(1e9,None)
for w in np.linspace(-1.6,-0.3,53):
    for Om in np.linspace(0.05,0.5,46):
        c2=chi2(DM_int(lambda x:np.sqrt(Om*(1+x)**3+(1-Om)*(1+x)**(3*(1+w)))))
        if c2<bw[0]: bw=(c2,(w,Om))
res[f"平坦 wCDM（w = {bw[1][0]:.2f}、Ωm = {bw[1][1]:.2f}）"]=bw[0]
print("\n模型                                χ²       Δχ²（ΛCDM との差）  自由なパラメータ（定数のほか）")
npar={"ΛCDM（平坦、Ωm 最適）":1,"R_h = ct（平坦、a ∝ t、c·t=一定）":0,"ミルン（空っぽ、開いた a ∝ t）":0,"アインシュタイン–ド・ジッター（Ωm = 1）":0}
for k,v in res.items(): print(f"  {k:34s} {v:9.1f}   {v-res['ΛCDM（平坦、Ωm 最適）']:+8.1f}           {npar.get(k,2)}")
N=len(z)
print(f"\n  データ数 {N}。ΛCDM の χ²/自由度 = {res['ΛCDM（平坦、Ωm 最適）']/(N-2):.3f}")
# 赤方偏移の区間ごとの残差（R_h=ct − ΛCDM の予言の差、等級）
def mu_of(DM): return 5*np.log10((1+zh)*DM)
DL=DM_int(lambda x:np.sqrt(OmB*(1+x)**3+1-OmB)); DR=np.log(1+z)
def off(DM):
    r=m-mu_of(DM); return (one@Ci@r)/(one@Ci@one)
print("\n  z の区間    データの平均残差（ΛCDM 基準、等級）   R_h=ct の予言の差")
rL=m-mu_of(DL)-off(DL); dRL=(mu_of(DR)+off(DR))-(mu_of(DL)+off(DL))
for lo,hi in [(0.01,0.05),(0.05,0.1),(0.1,0.2),(0.2,0.4),(0.4,0.7),(0.7,1.0),(1.0,2.3)]:
    s=(z>=lo)&(z<hi)
    if s.sum()==0: continue
    w=1/np.diag(C)[s]
    print(f"  {lo:4.2f}〜{hi:4.2f} ({s.sum():4d})   {np.sum(w*rL[s])/w.sum():+.3f} ± {1/np.sqrt(w.sum()):.3f}            {np.mean(dRL[s]):+.3f}")
