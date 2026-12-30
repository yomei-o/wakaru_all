# c 定理を、もつれのエントロピーで見る（強劣加法性 ⇒ c(r) = 3 r dS/dr は r について減る：Casini–Huerta 2004）
# 場：一次元の格子フェルミオン（ホッピング 1、交互ポテンシャル ±m ＝ 質量 m のディラック場、半分の充填）
# 質量ゼロなら S = (1/3) ln r + 定数（c = 1）。質量 m の種は r ≫ 1/m で抜け、c(r) は種の数を数える
import numpy as np
Lc=1<<13
kk=2*np.pi*np.arange(Lc)/Lc
def corr(m):
    h=-(1+np.exp(-1j*kk)); E=np.sqrt(m*m+np.abs(h)**2)
    Caa=0.5*(1-m/E); Cbb=0.5*(1+m/E); Cab=-0.5*h/E      # 下のバンドへの射影
    f=lambda a:np.fft.ifft(a)                          # (1/Lc) Σ_k e^{+ik d}
    return f(Caa),f(Cab),f(np.conj(Cab)),f(Cbb)
def S_of(C,r):
    Caa,Cab,Cba,Cbb=C; n=r//2; d=(np.arange(n)[:,None]-np.arange(n)[None,:])%Lc
    M=np.empty((2*n,2*n),complex); M[0::2,0::2]=Caa[d]; M[0::2,1::2]=Cab[d]; M[1::2,0::2]=Cba[d]; M[1::2,1::2]=Cbb[d]
    nu=np.clip(np.linalg.eigvalsh(M),1e-15,1-1e-15)
    return float(-np.sum(nu*np.log(nu)+(1-nu)*np.log(1-nu)))
rs=np.unique(2*np.round(np.geomspace(2,1024,27)).astype(int))
def cfun(masses):
    S=np.zeros(len(rs))
    for m in masses:
        C=corr(m); S+=np.array([S_of(C,r) for r in rs])
    c=3*np.diff(S)/np.diff(np.log(rs)); rm=np.sqrt(rs[1:]*rs[:-1]); return rm,c
res=[]
for lab,ms in [("質量ゼロ 1 種",[0.0]),("1 種 m = 0.03",[0.03]),("3 種 m = 0.003, 0.03, 0.3",[0.003,0.03,0.3])]:
    rm,c=cfun(ms); res.append((lab,rm,c))
    print(lab); print("   r   :"," ".join(f"{x:7.1f}" for x in rm[::3]))
    print("   c(r):"," ".join(f"{x:7.3f}" for x in c[::3]))
    print("   最大の増え（単調なら ≤ 0）",f"{np.max(np.diff(c)):.2e}",flush=True)
import json; json.dump([(l,list(map(float,r)),list(map(float,c))) for l,r,c in res],open("qg11_out.json","w"))
