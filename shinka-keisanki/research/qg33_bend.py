# 「負荷でクロックが遅れる」格子で、光は曲がるか。時計だけ遅れる場合と、時計と物差しの両方が変わる場合
# 2 次元の局所更新（離散波動方程式 u_tt = v(x,y)² ∇²u）。v = 局所の伝わる速さ（遠くの目盛り）
#   時計だけ：v = N = 1 − ε/r      → 屈折率 n ≈ 1 + ε/r  → 理論の曲がり 2ε/b
#   時計＋物差し：v = N² ≈ 1 − 2ε/r → n ≈ 1 + 2ε/r        → 理論の曲がり 4ε/b（一般相対論、1919 年の日食）
import numpy as np, sys
eps=float(sys.argv[1]) if len(sys.argv)>1 else 3.0
NX,NY=1500,640; X0,Y0=750,400; a=12.0; b=200.0; dt=0.5
y,x=np.mgrid[0:NY,0:NX].astype(float); r=np.sqrt((x-X0)**2+(y-Y0)**2+a*a)
def run(power):
    v=(1-eps/r)**power; v2=v*v
    k0=2*np.pi/6; w0=40.0; xs=200.0; ys=Y0-b
    env=np.exp(-((x-xs)**2)/(2*40**2)-((y-ys)**2)/(2*w0**2))
    u=env*np.cos(k0*(x-xs)); u_old=env*np.cos(k0*(x-xs+dt))   # +x へ進む波
    traj=[]
    for n in range(int(1250/dt)):
        lap=np.zeros_like(u); lap[1:-1,1:-1]=u[2:,1:-1]+u[:-2,1:-1]+u[1:-1,2:]+u[1:-1,:-2]-4*u[1:-1,1:-1]
        u_new=2*u-u_old+dt*dt*v2*lap; u_old,u=u,u_new
        if n%50==0:
            E=((u-u_old)/dt)**2; s=E.sum(); traj.append(((E*x).sum()/s,(E*y).sum()/s))
    return np.array(traj)
def theory(k):   # 屈折率 n = 1/v の光線の曲がり ∫ ∂_y ln n dx（直線 y = Y0 − b に沿って、軟化つき）
    xx=np.linspace(-20000,20000,400001); rr=np.sqrt(xx**2+b*b+a*a)
    lnn=-k*np.log(1-eps/rr); d=np.gradient(lnn,rr)*(b/rr)   # ∂_y ln n = (d ln n/dr)(∂r/∂y)、y 方向の成分の大きさ
    return np.trapezoid(d,xx)
def ray(pw):
    q=np.array([X0-20000.0,Y0-b]); pp=np.array([1.0,0.0]); h=1e-3
    def vf(q): rr=np.sqrt((q[0]-X0)**2+(q[1]-Y0)**2+a*a); return (1-eps/rr)**pw
    while q[0]<X0+20000:
        g=np.array([(vf(q+[h,0])-vf(q-[h,0]))/(2*h),(vf(q+[0,h])-vf(q-[0,h]))/(2*h)])
        nn=np.linalg.norm(pp); q=q+0.5*vf(q)*pp/nn; pp=pp-0.5*nn*g
    return np.arctan2(pp[1],pp[0])
for lab,pw in [("時計だけ（v = N）",1),("時計＋物差し（v = N²）",2)]:
    tr=run(pw); s=tr[:,0]; sel=(s>X0+250)&(s<NX-200); pre=(s>300)&(s<X0-350)
    def ang(m): p=np.polyfit(tr[m,0],tr[m,1],1); return np.arctan(p[0])
    al=ang(sel)-ang(pre); print("   前の角度",round(ang(pre),4),"後の角度",round(ang(sel),4),"点の数",pre.sum(),sel.sum())
    print(f"   光線の追跡（同じ速さの場、幾何光学）：{ray(pw):.4f}")
    print(f"{lab}: 数値の曲がり {al:.4f} rad（質量の側へ）、点質量の近似 {2*pw*eps/b:.4f}",flush=True)
