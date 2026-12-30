# SU(5) のもう一つの予言：b クォークと τ は同じ組（5̄）に入るので、統一点で m_b = m_τ（湯川が等しい）
# 1 ループで湯川とゲージを M_Z から統一点まで走らせ、R = y_b/y_τ が統一点で 1 になるかを見る
import numpy as np
MZ=91.1876; v=246.22
ainv=np.array([59.019,29.585,8.475]); g0=np.sqrt(4*np.pi/ainv)
mt,mb,mtau=170.0,2.86,1.746   # M_Z での MS-bar 質量の目安（m_b(m_b)=4.18 を QCD で M_Z へ）
def beta(y,g,model):
    yt,yb,yta=y; g1,g2,g3=g; k=1/(16*np.pi**2)
    if model=="SM":
        Y2=3*yt**2+3*yb**2+yta**2
        dt=yt*(1.5*(yt**2-yb**2)+Y2-8*g3**2-9/4*g2**2-17/20*g1**2)
        db=yb*(1.5*(yb**2-yt**2)+Y2-8*g3**2-9/4*g2**2-1/4*g1**2)
        dta=yta*(1.5*yta**2+Y2-9/4*g2**2-9/4*g1**2)
        b=np.array([41/10,-19/6,-7])
    else:
        dt=yt*(6*yt**2+yb**2-16/3*g3**2-3*g2**2-13/15*g1**2)
        db=yb*(6*yb**2+yt**2+yta**2-16/3*g3**2-3*g2**2-7/15*g1**2)
        dta=yta*(4*yta**2+3*yb**2-3*g2**2-9/5*g1**2)
        b=np.array([33/5,1,-3])
    return k*np.array([dt,db,dta]),k*b*g**3
def run(model,tanb=None,n=6000):
    if model=="SM": y=np.sqrt(2)*np.array([mt,mb,mtau])/v
    else:
        sb,cb=tanb/np.sqrt(1+tanb**2),1/np.sqrt(1+tanb**2)
        y=np.sqrt(2)*np.array([mt/sb,mb/cb,mtau/cb])/v
    g=g0.copy(); t=np.log(MZ); h=(np.log(1e17)-t)/n; R0=y[1]/y[2]
    best=None
    for i in range(n):
        def F(s): return np.concatenate(beta(s[:3],s[3:],model))
        s=np.concatenate([y,g]); k1=F(s);k2=F(s+h/2*k1);k3=F(s+h/2*k2);k4=F(s+h*k3)
        s=s+h/6*(k1+2*k2+2*k3+k4); y,g=s[:3],s[3:]; t+=h
        if not np.all(np.isfinite(y)) or y.max()>4*np.pi: return R0,None,None,None
        if best is None and g[0]>=g[1]: best=(np.exp(t),y[1]/y[2],y[0])  # α1 = α2 の点
    return (R0,)+best
print(f"M_Z での比 m_b/m_τ = {mb/mtau:.3f}")
r=run("SM"); print(f"標準模型：統一点（α1=α2, {r[1]:.1e} GeV）で y_b/y_τ = {r[2]:.3f}、y_t = {r[3]:.2f}")
print(f"{'tanβ':>6} {'M_GUT':>9} {'y_b/y_τ':>8} {'y_t(GUT)':>9}")
for tb in [1.2,1.5,1.8,2,3,5,10,20,30,40,50,55,60]:
    r=run("MSSM",tb)
    if r[1] is None: print(f"{tb:6g}   湯川が発散（摂動が壊れる）"); continue
    print(f"{tb:6g} {r[1]:9.2e} {r[2]:8.3f} {r[3]:9.2f}")
# ちょうど 1 になる tanβ、m_b の誤差への感度、ゲージだけのときの閉じた式
def solve(lo,hi,mbv=None):  # 注意：発散は +9 と扱うので、大きい側では発散の端を拾う
    global mb
    if mbv: old=mb; mb=mbv
    f=lambda tb: (lambda r: 9.0 if r[1] is None else r[2]-1)(run("MSSM",tb))
    for _ in range(40):
        m=(lo+hi)/2
        if (f(m)>0)==(f(lo)>0): lo=m
        else: hi=m
    if mbv: mb=old
    return (lo+hi)/2
print("小さい側の根:",round(solve(1.76,1.8),3))
aG=24.33; c=np.array([4/3,0,-16/3]); b=np.array([33/5,1,-3])
lnR=np.sum(c/(2*b)*np.log(ainv/aG))
print(f"ゲージだけ（湯川を無視）の閉じた式：R_GUT = {mb/mtau:.3f} × e^({lnR:.3f}) = {mb/mtau*np.exp(lnR):.3f}")
print(f"  1 に届くのに湯川が稼がねばならない分：ln(1/{mb/mtau*np.exp(lnR):.3f}) = {-np.log(mb/mtau*np.exp(lnR)):.3f}")
