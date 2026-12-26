# 電子の異常磁気モーメント a_e = C1(α/π) + C2(α/π)² + C3(α/π)³ + …（質量に依存しない QED の部分）
# 係数に ζ(3), ζ(5) が入っている
import mpmath as mp
mp.mp.dps = 30
z3, z5, pi, l2 = mp.zeta(3), mp.zeta(5), mp.pi, mp.log(2)
C1 = mp.mpf(1) / 2                                            # Schwinger 1948
C2 = mp.mpf(197) / 144 + pi**2 / 12 - pi**2 / 2 * l2 + mp.mpf(3) / 4 * z3   # Petermann, Sommerfield 1957
a4 = mp.polylog(4, mp.mpf(1) / 2)
C3 = (mp.mpf(83) / 72 * pi**2 * z3 - mp.mpf(215) / 24 * z5
      + mp.mpf(100) / 3 * ((a4 + l2**4 / 24) - pi**2 * l2**2 / 24)
      - mp.mpf(239) / 2160 * pi**4 + mp.mpf(139) / 18 * z3 - mp.mpf(298) / 9 * pi**2 * l2
      + mp.mpf(17101) / 810 * pi**2 + mp.mpf(28259) / 5184)   # Laporta, Remiddi 1996
print('C2 =', mp.nstr(C2, 12), ' (文献値 -0.328478965579...)')
print('C3 =', mp.nstr(C3, 12), ' (文献値 1.181241456587...)')
# 各項の寄与：ζ(3) の項がどれだけ効いているか
print('C2 の ζ(3) 項 =', mp.nstr(mp.mpf(3)/4*z3, 8))
print('C3 の ζ(3) 項 =', mp.nstr(mp.mpf(83)/72*pi**2*z3 + mp.mpf(139)/18*z3, 8), ' ζ(5) 項 =', mp.nstr(-mp.mpf(215)/24*z5, 8))
# 測定と比べる：α^-1 = 137.035999206（Rb 2020）、C4 = -1.9122457649、C5 ≈ 6.737、ハドロン・弱い力など ≈ 1.7e-12 + 0.03e-12
al = 1 / mp.mpf('137.035999206'); x = al / pi
C4, C5 = mp.mpf('-1.9122457649'), mp.mpf('6.737')
mass_dep = mp.mpf('2.747578e-12')   # μ・τ のループ（質量に依存する QED 部分、文献のおおよその値）
had_ew = mp.mpf('1.693e-12') + mp.mpf('0.0303e-12')
terms = [C1 * x, C2 * x**2, C3 * x**3, C4 * x**4, C5 * x**5]
for k, tm in enumerate(terms, 1): print(f'order {k}: {mp.nstr(tm, 10)}')
ae = sum(terms) + mass_dep + had_ew
print('a_e (理論) =', mp.nstr(ae, 13), '  測定 (Fan ほか 2023) = 0.00115965218059(13)')
# α の測定（Rb 2020 と Cs 2018）でずれの符号が変わる
for name, ainv in [('Rb 2020', '137.035999206'), ('Cs 2018', '137.035999046')]:
    x = 1 / mp.mpf(ainv) / pi
    ae = C1*x + C2*x**2 + C3*x**3 + C4*x**4 + C5*x**5 + mass_dep + had_ew
    print(f'{name}: a_e(理論) − 測定 = {mp.nstr((ae - mp.mpf("0.00115965218059")) * 1e12, 4)} ×10^-12  (測定誤差 0.13)')
