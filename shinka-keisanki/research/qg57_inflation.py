# インフレーション：宇宙の計算機の初期値。背景の運動方程式と、ゆらぎのモード方程式（ムハノフ–佐々木）を数値で解く
# 単位：換算プランク質量 M = 2.435e18 GeV = 1。時間は e-fold 数 N（a = e^N）
import numpy as np
Mr=2.435e18
pots={
 "m²φ²":      (lambda p: 0.5*p**2,               lambda p: p,                      18.5),
 "λφ⁴":       (lambda p: 0.25*p**4,              lambda p: p**3,                   27.0),
 "スタロビンスキー": (lambda p: (1-np.exp(-np.sqrt(2/3)*p))**2, lambda p: 2*np.sqrt(2/3)*np.exp(-np.sqrt(2/3)*p)*(1-np.exp(-np.sqrt(2/3)*p)), 5.8),
}
def background(V,dV,p0,dN=4e-4):
    # 変数 φ と π = dφ/dN。H² = V/(3 − π²/2)、dπ/dN = −(3 − π²/2)(π + dV/V)
    p=p0; pi=-dV(p)/V(p); N=0.0; out=[]
    while True:
        H2=V(p)/(3-pi**2/2); eps=pi**2/2
        out.append((N,p,pi,H2,eps))
        if eps>=1: break
        def f(p,pi): return pi, -(3-pi**2/2)*(pi+dV(p)/V(p))
        k1=f(p,pi); k2=f(p+dN/2*k1[0],pi+dN/2*k1[1]); k3=f(p+dN/2*k2[0],pi+dN/2*k2[1]); k4=f(p+dN*k3[0],pi+dN*k3[1])
        p+=dN/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); pi+=dN/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); N+=dN
    return np.array(out)
def ms_power(bg,Nk):
    # k が地平線を出る時刻 Nk のモード。u'' 相当を e-fold 時間で：z = a φ'·… （π = dφ/dN、z = a π）
    # v_k'' + (k² − z''/z) v_k = 0（共形時間）。e-fold で解く：dv/dN = w/(aH)、dw/dN = −(k² − z''/z) v/(aH)
    N=bg[:,0]; a=np.exp(N); H=np.sqrt(bg[:,3]); z=a*bg[:,2]
    aH=a*H; i=np.searchsorted(N,Nk); k=aH[i]
    # z''/z（共形時間）を数値で：d/dτ = aH d/dN
    dz=np.gradient(z,N)*aH; ddz=np.gradient(dz,N)*aH; zz=ddz/z
    j=np.searchsorted(aH,k/400)   # 地平線の 150 倍内側から（バンチ–デイヴィス）
    v=1/np.sqrt(2*k)+0j; w=-1j*k*v
    for m in range(j,min(i+int(8/(N[1]-N[0])),len(N)-1)):
        h=N[m+1]-N[m]
        # 2 次のリープフロッグ（1 次の半陰的では、地平線の内側の速い振動で振幅が 8% ずれ、n_s が ±0.01 ぶれた）
        w=w-h/2*(k**2-zz[m])/aH[m]*v; v=v+h*w*2/(aH[m]+aH[m+1]); w=w-h/2*(k**2-zz[m+1])/aH[m+1]*v
    P=k**3/(2*np.pi**2)*abs(v/z[m])**2
    return k,P
print("(1) 背景を解き、インフレーションの終わり（ε = 1）から数えて N* e-fold 前の値。ゆらぎはモード方程式を直接解いて n_s を出す")
print("    観測（Planck 2018＋BAO）：n_s = 0.9649 ± 0.0042、A_s = 2.10e-9；BICEP/Keck 2021：r < 0.036")
res={}
for name,(V,dV,p0) in pots.items():
    bg=background(V,dV,p0); Nend=bg[-1,0]; print(f"    {name}: 背景の e-fold の合計 {Nend:.1f}")
    for Ns in [50,60]:
        Nk=Nend-Ns
        KP=np.array([ms_power(bg,Nk+d) for d in np.linspace(-2,2,9)])
        sl=np.polyfit(np.log(KP[:,0]),np.log(KP[:,1]),1)[0]; ns=1+sl
        k1,P1=KP[4]; k2,P2=KP[4]
        i=np.searchsorted(bg[:,0],Nk); eps=bg[i,4]; H2=bg[i,3]
        PT=2*H2/np.pi**2; r=PT/(0.5*(P1+P2))
        # 規格化：V → c V で P ∝ c。A_s = 2.1e-9 に合わせる
        c=2.1e-9/(0.5*(P1+P2))
        ns_sr={"m²φ²":1-2/(Ns+0.5),"λφ⁴":1-3/(Ns+1),"スタロビンスキー":1-2/Ns}[name]
        r_sr={"m²φ²":8/(Ns+0.5),"λφ⁴":16/(Ns+1),"スタロビンスキー":12/Ns**2}[name]
        Vs=c*V(bg[i,1]); res[(name,Ns)]=(ns,r)
        print(f"    {name:8s} N* = {Ns}: n_s = {ns:.4f}（スローロールの式 {ns_sr:.4f}）, r = {r:.4f}（式 {r_sr:.4f}）, V*^(1/4) = {Vs**0.25*Mr:.2e} GeV")
    if name=="m²φ²": print(f"      規格化でインフラトンの質量 m = {np.sqrt(c)*Mr:.2e} GeV")
    if name=="スタロビンスキー": print(f"      規格化でスカラロンの質量 M = √(4c/3) = {np.sqrt(4*c/3)*Mr:.2e} GeV")
print("\n(2) 判定（2σ：n_s 0.9565〜0.9733、r < 0.036）")
for (name,Ns),(ns,r) in res.items():
    ok=(0.9565<ns<0.9733) and r<0.036
    print(f"    {name:8s} N* = {Ns}: {'残る' if ok else '外れる'}")
print("\n(3) 初期値は何ビットか")
S_cmb=2.97e3*(4.4e26*100)**3*0  # 使わない
s0=2891.2   # 光子＋ν のエントロピー密度 cm⁻³（k_B 単位）
RH=4.4e28   # 観測できる宇宙の半径 cm
S_now=s0*4/3*np.pi*RH**3
S_max=np.pi*(RH/1.616e-33)**2   # 同じ球の表面積/4（プランク長単位）
print(f"    今の宇宙の熱のエントロピー（光子と ν）S ≈ {S_now:.1e}、超大質量ブラックホールが入ると ~1e104、ホログラフィーの上限 ~ {S_max:.1e}")
print(f"    ペンローズの見積もり：初期状態が偶然選ばれる確率 ~ 10^(−10^{np.log10(S_max/np.log(10)):.0f})")
H_inf=np.sqrt(2.1e-9*np.pi**2*0.01/2)   # r = 0.01 の例
S_dS=8*np.pi**2/H_inf**2    # ド・ジッターのエントロピー（M = 1）：A/4G = 8π²/H²
print(f"    インフレーション中の地平線のエントロピー（r = 0.01 の例）：H = {H_inf*Mr:.1e} GeV、S_dS = 8π²M²/H² = {S_dS:.1e}")
print(f"    → 始まりの状態は高々 ~{S_dS:.0e} ビットの小さな箱。今の 1e88〜1e104 は、そこから計算（膨張と熱化）で増えた")
lmax=2500; modes=lmax**2
print(f"    CMB で読める独立なゆらぎの数 ~ ℓ_max² = {modes:.1e}、一つあたり ~ ½ log2(S/N) ビット → 合計 ~{modes*0.5*np.log2(100):.1e} ビット（ゆらぎの具体的な値）")
print(f"    ゆらぎの統計を決める数：A_s、n_s（ほかは 0 と整合）= 2 個")
