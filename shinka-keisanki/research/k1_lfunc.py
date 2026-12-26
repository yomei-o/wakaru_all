# ディリクレ L 関数の完備化 Λ(s,χ) を、近似関数等式（不完全ガンマ）で速く計算する
import mpmath as mp
mp.mp.dps = 20
def kron(d, n):
    # クロネッカー記号 (d/n)、n > 0
    from sympy import jacobi_symbol
    if n == 0: return 0
    r = 1
    while n % 2 == 0:
        n //= 2
        if d % 2 == 0: return 0
        r *= 1 if d % 8 in (1, 7) else -1
    if n == 1: return r
    return r * int(jacobi_symbol(d % n, n))
def make_lambda(chi, q, a, eps):
    # chi: list χ(0..q-1)（複素）、a = 0（偶）/ 1（奇）、eps：根数
    M = int(4.2 * mp.sqrt(q)) + 5
    cs = [chi[n % q] for n in range(M + 1)]
    def Lam(s):
        tot = mp.mpc(0)
        A = (q / mp.pi); s = mp.mpc(s)
        for n in range(1, M + 1):
            c = cs[n]
            if c == 0: continue
            x = mp.pi * n * n / q
            t1 = c * n ** (-s) * A ** ((s + a) / 2) * mp.gammainc((s + a) / 2, x) * n ** 0
            t2 = mp.conj(c) * n ** (-(1 - s)) * A ** ((1 - s + a) / 2) * mp.gammainc((1 - s + a) / 2, x)
            tot += t1 + eps * t2
        return tot
    return Lam
def gauss_eps(chi, q, a):
    tau = mp.fsum(chi[n] * mp.expjpi(2 * mp.mpf(n) / q) for n in range(1, q))
    return tau / ((1j) ** a * mp.sqrt(q))
if __name__ == '__main__':
    # 検証：実指標 d = 5（偶）、複素指標 q = 7
    for q, chi, a in [(5, [kron(5, n) for n in range(5)], 0),
                      (13, None, None)]:
        if chi is None:
            g = 2  # 13 の原始根
            ind = {pow(g, k, 13): k for k in range(12)}
            chi = [0] + [mp.expjpi(2 * mp.mpf(ind[n]) / 12) for n in range(1, 13)]
            a = 0 if abs(chi[12] - 1) < 1e-9 else 1
        eps = gauss_eps(chi, q, a)
        Lam = make_lambda(chi, q, a, eps)
        for s in [mp.mpc(0.5, 3.0), mp.mpc(0.7, 10.0)]:
            direct = (q / mp.pi) ** ((s + a) / 2) * mp.gamma((s + a) / 2) * mp.dirichlet(s, chi)
            print(q, a, 'eps', mp.nstr(eps, 6), s, mp.nstr(Lam(s), 10), mp.nstr(direct, 10))
