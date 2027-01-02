# 修正理論を、既存のデータだけで裁く
import numpy as np
c=2.998e8; H0=67.4e3/3.086e22; a0=1.2e-10
print("(1) MOND の加速度 a0 と宇宙の膨張：cH0/2π =",f"{c*H0/(2*np.pi):.3e} m/s²（a0 = 1.2e-10 と {c*H0/(2*np.pi)/a0:.2f} 倍）")
print("\n(2) 学習の見方から作った模型：重力の勾配 g にショットノイズ（分散 g·a0）が乗り、実現する加速度はその二乗平均の平方根")
print("    a = √(g² + g a0)。小さい g で √(g a0)（MOND の深い領域）、大きい g で g + a0/2（ニュートン＋一定の余り）")
y=np.logspace(-3,3,13)
rar=1/(1-np.exp(-np.sqrt(y)))    # McGaugh–Lelli–Schombert 2016 の当てはめ（g† = 1.2e-10）
ours=np.sqrt(1+1/y); simple=0.5+np.sqrt(0.25+1/y)
print("    g_bar/a0   RAR（観測の当てはめ）  この模型   MOND の simple")
for a,b,cc,d in zip(y,rar,ours,simple): print(f"    {a:8.3f}   {b:10.4f}   {cc:10.4f}   {d:10.4f}")
dev=np.max(np.abs(np.log10(ours/rar))); print(f"    RAR との最大のずれ {dev:.3f} dex（観測の散らばり ~0.13 dex）")
GM=1.32712e20; AU=1.496e11
def precess(a_au,e,A,norb=40):
    # 太陽へ向かう一定の余分な加速度 A を入れて軌道を積分、近日点の移動（rad/周）を LRL ベクトルで測る
    a=a_au*AU; r=np.array([a*(1-e),0.0]); v=np.array([0.0,np.sqrt(GM*(1+e)/(a*(1-e)))])
    P=2*np.pi*np.sqrt(a**3/GM); dt=P/20000; n=int(norb*P/dt)
    def acc(r):
        d=np.linalg.norm(r); return -GM*r/d**3 - A*r/d
    ang=[]; tt=[]
    aa=acc(r)
    for i in range(n):
        v=v+0.5*dt*aa; r=r+dt*v; aa=acc(r); v=v+0.5*dt*aa
        if i%2000==0:
            h=r[0]*v[1]-r[1]*v[0]; Lv=np.array([v[1]*h,-v[0]*h])-GM*r/np.linalg.norm(r)
            ang.append(np.arctan2(Lv[1],Lv[0])); tt.append(i*dt)
    ang=np.unwrap(ang); sl=np.polyfit(np.array(tt),ang,1)[0]
    return sl*3.156e7*100*206265   # ″/世紀
print("\n(3) 太陽系の惑星で、一定の余分な加速度 A がつくる近日点の移動（軌道を数値で積分）")
for name,aau,e in [("土星",9.537,0.0565),("天王星",19.19,0.0457),("海王星",30.07,0.0113)]:
    for lab,A in [("この模型 a0/2",a0/2),("パイオニア異常 8.74e-10",8.74e-10)]:
        p=precess(aau,e,A,norb=6 if name!="土星" else 20)
        print(f"    {name} {lab:22s}: {p:+.2f}″/世紀",flush=True)
print("    惑星暦で許される余分な近日点移動は、土星で約 ±0.05″/世紀（Pitjeva–Pitjev 2013 の EPM、記憶からの目安）。この模型は約 100 倍、パイオニア型は 1000 倍以上はみ出す")
print("\n(4) フライバイ異常：アンダーソンら 2008 の経験式 ΔV = K V∞ (cos δi − cos δo)、K = 2ωR/c")
K=2*7.292e-5*6.371e6/c; print(f"    K = {K:.4e}")
fl=[("ガリレオ 1990",8.949,-12.52,-34.15,3.92),("NEAR 1998",6.851,-20.76,-71.96,13.46),("カッシーニ 1999",16.01,-12.92,-4.99,-2.0),
    ("ロゼッタ 2005",3.863,-2.81,-34.29,1.80),("メッセンジャー 2005",4.056,31.44,-31.92,0.02)]
for n,V,di,do,obs in fl:
    pred=K*V*1e3*(np.cos(np.radians(di))-np.cos(np.radians(do)))*1e3
    print(f"    {n:12s}: 式 {pred:+6.2f} mm/s、報告 {obs:+6.2f} mm/s")
print("    後の接近（ロゼッタ 2007・2009、ジュノー 2013 など）では、mm/s 規模の異常は報告されていない → 経験式は当てはめにすぎなかった")
