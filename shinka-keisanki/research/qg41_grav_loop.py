# 重力も「換算表の一周のずれ」か：向き（局所の座標軸）の換算を一周すると回る角度 = 曲率
import numpy as np
print("(1) 球面の上で、矢印を「向きを変えないように」運んで緯度 θ₀ の円を一周すると、どれだけ回るか")
for th0 in [np.pi/6,np.pi/3,np.pi/2]:
    # 3 次元で矢印を持ち、毎ステップ接平面へ射影（局所の「向きを変えない」運び方）。基底の公式は使わない
    n=200000; ph=np.linspace(0,2*np.pi,n+1)
    pos=lambda f: np.array([np.sin(th0)*np.cos(f),np.sin(th0)*np.sin(f),np.cos(th0)])
    eth=lambda f: np.array([np.cos(th0)*np.cos(f),np.cos(th0)*np.sin(f),-np.sin(th0)])
    v=eth(0.0)
    for i in range(1,n+1):
        p=pos(ph[i]); v=v-np.dot(v,p)*p; v/=np.linalg.norm(v)
    e1=eth(2*np.pi); e2=np.cross(pos(2*np.pi),e1)
    rot=np.arctan2(np.dot(v,e2),np.dot(v,e1))%(2*np.pi); hol=(2*np.pi*(1-np.cos(th0)))%(2*np.pi)
    print(f"  θ₀ = {np.degrees(th0):.0f}°: 一周後の回転 {rot:.5f} rad、囲んだ面積 2π(1 − cos θ₀)（mod 2π）= {hol:.5f}")
print("\n(2) 三角形だけで作った球（正二十面体を細かく分ける）：頂点の欠損角 2π − Σ(角) の合計")
def icosa():
    t=(1+5**0.5)/2
    V=np.array([[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]],float)
    F=[[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]]
    return V/np.linalg.norm(V,axis=1,keepdims=True),F
def subdiv(V,F):
    V=list(V); cache={}; NF=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in cache:
            m=(V[a]+V[b]); m=m/np.linalg.norm(m); V.append(m); cache[k]=len(V)-1
        return cache[k]
    for a,b,c in F:
        ab,bc,ca=mid(a,b),mid(b,c),mid(c,a); NF+= [[a,ab,ca],[b,bc,ab],[c,ca,bc],[ab,bc,ca]]
    return np.array(V),NF
V,F=icosa()
for lev in range(4):
    ang=np.zeros(len(V)); area=np.zeros(len(V))
    for f in F:
        P=V[f]
        for i in range(3):
            a,b,c=P[i],P[(i+1)%3],P[(i+2)%3]; u,w=b-a,c-a
            ang[f[i]]+=np.arccos(np.dot(u,w)/np.linalg.norm(u)/np.linalg.norm(w))
        A=0.5*np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0])); area[f]+=A/3
    d=2*np.pi-ang
    print(f"  {len(V):5d} 頂点：欠損角の合計 {d.sum():.10f}（4π = {4*np.pi:.10f}）、欠損角 / 面積 の平均 {np.mean(d/area):.4f}（曲率 1/R² = 1 に近づく）")
    V,F=subdiv(V,F)
print("\n(3) 地球を回るジャイロ（Gravity Probe B、高度約 642 km の極軌道）：一周ごとの換算のずれ（測地歳差）")
GM=3.986004e14; c=2.998e8; yr=3.15576e7
for r in [6.371e6+642e3,6.3781e6+642e3,7.0274e6]:
    Om=1.5*GM**1.5/(c*c*r**2.5)
    print(f"  r = {r/1e3:.1f} km：(3/2)(GM)^(3/2)/(c² r^(5/2)) = {Om*yr*206264.8e3:.0f} ミリ秒角/年（測定 6601.8 ± 18.3、GR の予言 6606.1）")
T=2*np.pi*np.sqrt(r**3/GM)
print(f"  一周 {T/60:.1f} 分ごとに {Om*T*206264.8e3:.4f} ミリ秒角ずつ回る")
print("  係数 3/2 は (1/2 + γ)：時計だけ（γ = 0）なら 1/3 の", f"{6606.1/3:.0f} ミリ秒角/年（60 と同じ γ の検査）")
