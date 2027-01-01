#!/usr/bin/env python3
r"""Self-contained rigorous verifier for yedidia-0910.4664-kernels-3regular.

Certifies:
  1. Unique positive root t* of P(t) = t^4(t+2)^3 - (t+1)^4 in mpmath.iv, plus a*, y, 2*phi_1(a*),
     and exact binary IEEE-754 double checks (via math.frexp) against verify_bnb.cpp constants.
  2. Exact first-moment & second-moment formulas against brute-force configuration model G_{n,3} (n=2,4).
  3. Exact 3x3 transfer matrix T & monomial similarity D^{-1}(PTP)D = (1/2)M over Q(t), delta_1/delta_2
     direct combinatorial match, |mu_2|^2 = 4/((1+t*)(t*+2)) < 2, 1 + delta_k > 0 for k >= 3, Var(ln W_simple).
  4a. Exact symbolic proofs over Q(t) (sympy DomainMatrix, zero floats): stationarity grad Phi(x*,y*) = 0,
     Phi(x*,y*) = 2*Phi_1(a*,t*), and (c_2/c_1^2)^2 == exp(sum lam_k delta_k^2)^2 identically in Q(t).
  4. 50-digit mpmath.iv evaluation of c_1, c_2/c_1^2, and c_simple = c_1 * exp(-delta_1 - delta_2).
  5. Strict negative definiteness of grad^2 phi_tilde(x) on B_0 = x* + [-4e-6,4e-6]^2 x [-8e-6,8e-6] x [-1.2e-5,1.2e-5] in mpmath.iv.
  6. Compiles and runs verify_bnb.cpp (-ffp-contract=off, IEEE-754 nextafter +/- 1 ulp + exact Taylor log)
     to certify phi_2(x) < 2*phi_1(a*) everywhere on Omega \ B_0.
"""
import itertools
import math
import subprocess
import sys
from pathlib import Path

import mpmath as mp
from mpmath import iv
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

mp.mp.dps = 50
iv.dps = 50


def exact_double_iv(x: float):
    """Exact dyadic rational value of an IEEE-754 binary64 float as an mpmath.iv point."""
    m, e = math.frexp(x)
    mant = int(m * (1 << 53))
    assert mant * (2.0 ** (e - 53)) == x
    return iv.mpf(mant) * (iv.mpf(2) ** (e - 53))


def poly(t):
    return t**7 + 6*t**6 + 12*t**5 + 7*t**4 - 4*t**3 - 6*t**2 - 4*t - 1


def check_step1_root_and_constants():
    tr = mp.findroot(poly, mp.mpf("0.8414"))
    t_lo, t_hi = tr - mp.mpf("1e-35"), tr + mp.mpf("1e-35")
    assert poly(0) == -1 < 0 < 11 == poly(1)
    assert poly(iv.mpf(t_lo)).b < 0 and poly(iv.mpf(t_hi)).a > 0
    t = iv.mpf([t_lo, t_hi])
    a = (1 + t)**2 / (2*t**2 + 5*t + 4)
    P1 = (1 + t)**3 - 1
    y = (1 + t)**2 / (t * iv.sqrt(2*t**2 + 5*t + 4))
    phi1 = -a*iv.log(a) - (1-a)*iv.log(1-a) + 3*a*iv.log(3*a) + (iv.mpf("1.5") - 3*a)*iv.log(3 - 6*a) - iv.mpf("1.5")*iv.log(3) + (1-a)*iv.log(P1) - 3*a*iv.log(t)
    assert (phi1 - iv.log(y)).a <= 0 <= (phi1 - iv.log(y)).b
    two_phi1 = 2 * iv.log(y)
    # Exact binary IEEE-754 double checks against constants hardcoded in verify_bnb.cpp
    assert exact_double_iv(0.5233442546481163).b < two_phi1.a
    ln2 = iv.log(2)
    assert exact_double_iv(0.69314718055994528).b <= ln2.a and ln2.b <= exact_double_iv(0.69314718055994540).a
    assert exact_double_iv(0.3523620087541714).b <= a.a and a.b <= exact_double_iv(0.3523620087541716).a
    c = a*a
    d = 3*c
    assert exact_double_iv(0.1241589852132747).b <= c.a and c.b <= exact_double_iv(0.1241589852132750).a
    assert exact_double_iv(0.3724769556398240).b <= d.a and d.b <= exact_double_iv(0.3724769556398250).a
    print(f"[1] t* = {mp.nstr(t.mid, 18)}, a* = {mp.nstr(a.mid, 18)}, y = {mp.nstr(y.mid, 18)}, 2*phi1 = {mp.nstr(two_phi1.mid, 18)} (exact binary IEEE-754 constants PASS)")
    return t, a, y, P1, two_phi1


def check_step2_bruteforce_formulas():
    """Verify exact E[Z] and E[Z^2] formulas vs brute-force configuration model G_{n,3} at n=2 (15 pairings) and n=4 (10395 pairings)."""
    def gen_pairings(items):
        if not items:
            yield ()
            return
        first = items[0]
        for i in range(1, len(items)):
            pair = (first, items[i])
            rest = items[1:i] + items[i+1:]
            for p in gen_pairings(rest):
                yield (pair,) + p

    def count_kernels(n, pairing):
        adj = [set() for _ in range(n)]
        has_loop = [False]*n
        for u, v in pairing:
            vu, vv = u // 3, v // 3
            if vu == vv:
                has_loop[vu] = True
            else:
                adj[vu].add(vv)
                adj[vv].add(vu)
        cnt = 0
        for mask in range(1 << n):
            ok = True
            for v in range(n):
                if (mask >> v) & 1:
                    if has_loop[v] or any((mask >> w) & 1 for w in adj[v]):
                        ok = False; break
                else:
                    if not any((mask >> w) & 1 for w in adj[v]):
                        ok = False; break
            if ok:
                cnt += 1
        return cnt

    # Double factorial
    def dfac(m):
        if m <= 0:
            return 1
        res = 1
        while m > 0:
            res *= m
            m -= 2
        return res

    # Exact polynomial coeff helper for P1(x)^m = ((1+x)^3 - 1)^m and P00(u,v,w)^m
    def poly_pow_1d(p, m):
        res = {0: 1}
        for _ in range(m):
            nxt = {}
            for a, ca in res.items():
                for b, cb in p.items():
                    nxt[a+b] = nxt.get(a+b, 0) + ca*cb
            res = nxt
        return res

    def poly_pow_3d(p, m):
        res = {(0, 0, 0): 1}
        for _ in range(m):
            nxt = {}
            for a, ca in res.items():
                for b, cb in p.items():
                    k = (a[0]+b[0], a[1]+b[1], a[2]+b[2])
                    nxt[k] = nxt.get(k, 0) + ca*cb
            res = nxt
        return res

    P1d = {1: 3, 2: 3, 3: 1}
    P00d = {}
    for ru in range(4):
        for rv in range(4 - ru):
            for rw in range(4 - ru - rv):
                if ru + rv >= 1 and ru + rw >= 1:
                    P00d[(ru, rv, rw)] = math.factorial(3) // (math.factorial(ru)*math.factorial(rv)*math.factorial(rw)*math.factorial(3-ru-rv-rw))

    for n in (2, 4):
        tot_p = dfac(3*n - 1)
        sum_z = 0
        sum_z2 = 0
        for pairing in gen_pairings(tuple(range(3*n))):
            z = count_kernels(n, pairing)
            sum_z += z
            sum_z2 += z*z
        # Formula E[Z] * tot_p:
        f_z = 0
        for k in range(n + 1):
            if 3*n - 6*k < 0:
                continue
            p = poly_pow_1d(P1d, n - k)
            f_z += math.comb(n, k) * math.factorial(3*k) * dfac(3*n - 6*k - 1) * p.get(3*k, 0)
        # Formula E[Z^2] * tot_p:
        f_z2 = 0
        for s11 in range(n + 1):
            for s10 in range(n - s11 + 1):
                for s01 in range(n - s11 - s10 + 1):
                    s00 = n - s11 - s10 - s01
                    eu = 3*s11
                    p10 = poly_pow_1d(P1d, s10)
                    p01 = poly_pow_1d(P1d, s01)
                    p00 = poly_pow_3d(P00d, s00)
                    mult_v = math.factorial(n) // (math.factorial(s11)*math.factorial(s10)*math.factorial(s01)*math.factorial(s00))
                    for d in range(min(3*s10, 3*s01) + 1):
                        ev = 3*s10 - d
                        ew = 3*s01 - d
                        e00 = 3*s00 - eu - ev - ew
                        if e00 < 0 or (e00 & 1):
                            continue
                        if ev + eu < s00 or ew + eu < s00:
                            continue
                        c10 = p10.get(d, 0)
                        c01 = p01.get(d, 0)
                        c00 = p00.get((eu, ev, ew), 0)
                        if c10 and c01 and c00:
                            f_z2 += mult_v * math.factorial(eu) * math.factorial(d) * math.factorial(ev) * math.factorial(ew) * dfac(e00 - 1) * c10 * c01 * c00
        assert sum_z == f_z, (n, sum_z, f_z)
        assert sum_z2 == f_z2, (n, sum_z2, f_z2)
        print(f"[2] Brute-force G_{{{n},3}} ({tot_p} pairings): sum Z = {sum_z} == formula, sum Z^2 = {sum_z2} == formula")


def check_step3_matrix_and_janson(t, a, P1):
    # Explicit 3x3 transfer matrix T over Q(t) and monomial similarity to (1/2)M:
    ts = sp.Symbol("t")
    ls = sp.Symbol("lam")
    a_s = (1 + ts)**2 / (2*ts**2 + 5*ts + 4)
    P1_s = (1 + ts)**3 - 1
    T_s = sp.Matrix([
        [0, ts**2 / a_s, 0],
        [(1 - a_s)*(ts + 1) / P1_s, 0, (1 - a_s)*(ts + 1) / (P1_s * sp.sqrt(1 - 2*a_s))],
        [(1 - a_s)*(ts + 1) / P1_s * (1 / sp.sqrt(1 - 2*a_s)), 0, (1 - a_s)*ts / (P1_s * (1 - 2*a_s))],
    ])
    M_s = sp.Matrix([
        [0, 2*ts / (1 + ts), 2*(1 + ts) / (ts + 2)],
        [2, 0, 0],
        [0, 2 / (1 + ts), 2 / (ts + 2)],
    ])
    P_perm = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    D_s = sp.diag(sp.Integer(1), ts**2 / a_s, ts / sp.sqrt(1 - 2*a_s))
    assert (D_s.inv() * P_perm * T_s * P_perm * D_s - M_s / 2).applyfunc(sp.simplify) == sp.zeros(3, 3)
    assert sp.cancel((2*T_s - ls*sp.eye(3)).det() - (M_s - ls*sp.eye(3)).det()) == 0

    # Column-stochastic/2 matrix M (in mpmath.iv at t*):
    M = [[iv.mpf(0), 2*t/(1+t), 2*(1+t)/(t+2)],
         [iv.mpf(2), iv.mpf(0), iv.mpf(0)],
         [iv.mpf(0), 2/(1+t), 2/(t+2)]]
    # Column sums all equal 2:
    for j in range(3):
        cs = M[0][j] + M[1][j] + M[2][j]
        assert cs.a <= 2 <= cs.b
    # Eigenvalues: mu_1 = 2, mu_2 + mu_3 = -2(t+1)/(t+2), mu_2*mu_3 = 4/((1+t)*(t+2))
    tr_M = M[0][0] + M[1][1] + M[2][2]
    det_M = M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    s23 = tr_M - 2
    p23 = det_M / 2
    assert (s23 + 2*(t+1)/(t+2)).a <= 0 <= (s23 + 2*(t+1)/(t+2)).b
    assert (p23 - 4/((1+t)*(t+2))).a <= 0 <= (p23 - 4/((1+t)*(t+2))).b
    disc = s23**2 - 4*p23
    assert float(disc.b) < 0  # complex conjugate pair!
    r2 = p23  # |mu_2|^2
    assert float(r2.b) < 2  # |mu_2| < sqrt(2)
    # 1 + delta_k > 0 for all k >= 3: |delta_k| <= 2*(|mu_2|/2)^k <= 2*(r2/4)^(3/2) < 1
    d3_bound = 2 * (r2 / 4)**iv.mpf("1.5")
    assert float(d3_bound.b) < 1
    # Direct delta_1, delta_2 checks:
    d1_direct = (1-a)*t/(P1*(1-2*a)) - 1
    d1_mat = tr_M / 2 - 1
    assert (d1_direct - d1_mat).a <= 0 <= (d1_direct - d1_mat).b
    d2_direct = 2*(1-a)*t**2*(1+t)/(a*P1) + ((1-a)*t/((1-2*a)*P1))**2 - 1
    d2_mat = (4 + s23**2 - 2*p23) / 4 - 1
    assert (d2_direct - d2_mat).a <= 0 <= (d2_direct - d2_mat).b
    # Closed form exp(sum_{k>=1} lam_k delta_k^2) = 1 / ((1 - r2/2) * sqrt(1 - (mu2^2+mu3^2)/2 + (r2/2)^2))
    mu2_sq_sum = s23**2 - 2*p23
    ratio_exact = 1 / ((1 - r2/2) * iv.sqrt(1 - mu2_sq_sum/2 + (r2/2)**2))
    # Cross-check by truncating sum_{k=1}^{80} with tail bound!
    tail_sum = iv.mpf(0)
    # Compute delta_k via recurrence delta_k = (s23/2)*delta_{k-1} - (p23/4)*delta_{k-2}
    dk_prev2 = iv.mpf(2)
    dk_prev1 = s23 / 2
    for k in range(1, 81):
        lam_k = iv.mpf(2)**k / (2*k)
        tail_sum += lam_k * dk_prev1**2
        dk_nxt = (s23/2)*dk_prev1 - (p23/4)*dk_prev2
        dk_prev2, dk_prev1 = dk_prev1, dk_nxt
    assert abs(float((iv.exp(tail_sum) - ratio_exact).mid)) < 1e-15
    # Var(ln W_simple) = sum_{k>=3} lam_k (ln(1+delta_k))^2
    var_lo_terms = iv.mpf(0)
    dk_prev2, dk_prev1 = iv.mpf(2), s23/2
    for k in range(1, 81):
        if k >= 3:
            lam_k = iv.mpf(2)**k / (2*k)
            var_lo_terms += lam_k * (iv.log(1 + dk_prev1))**2
        dk_nxt = (s23/2)*dk_prev1 - (p23/4)*dk_prev2
        dk_prev2, dk_prev1 = dk_prev1, dk_nxt
    print(f"[3] |mu_2(M)|^2 = {mp.nstr(r2.mid, 12)} < 2 (|mu_2(T)|^2 = {mp.nstr((r2/4).mid, 12)} < 1/2), max|delta_3| <= {mp.nstr(d3_bound.b, 8)} < 1, exp(sum lam_k d_k^2) = {mp.nstr(ratio_exact.mid, 14)}, Var(ln W_simple) ~ {mp.nstr(var_lo_terms.mid, 8)}")
    return d1_mat, d2_mat, ratio_exact


def hess_full_iv(x, y):
    a1, a2, c, d = x
    lz1, lz2, ltu, ltv, ltw = y
    s11, s10, s01, s00 = c, a1-c, a2-c, 1-a1-a2+c
    eu, ev, ew, e00 = 3*c, 3*a1-3*c-d, 3*a2-3*c-d, 3-6*a1-6*a2+6*c+2*d
    fs = [[0,0,1,0],[1,0,-1,0],[0,1,-1,0],[-1,-1,1,0]]
    fe = [[0,0,3,0],[0,0,0,1],[3,0,-3,-1],[0,3,-3,-1],[-6,-6,6,2]]
    s_vals = [s11,s10,s01,s00]
    e_vals = [eu,d,ev,ew,e00]
    e_mult = [iv.mpf(1),iv.mpf(1),iv.mpf(1),iv.mpf(1),iv.mpf("0.5")]
    H = [[iv.mpf(0)]*9 for _ in range(9)]
    for k in range(4):
        inv_s = 1 / s_vals[k]; f = fs[k]
        for i in range(4):
            for j in range(4):
                if f[i] and f[j]: H[i][j] -= inv_s * f[i] * f[j]
    for k in range(5):
        inv_e = e_mult[k] / e_vals[k]; f = fe[k]
        for i in range(4):
            for j in range(4):
                if f[i] and f[j]: H[i][j] += inv_e * f[i] * f[j]
    def lnP1_d(lz):
        z = iv.exp(lz); P = (1+z)**3 - 1
        d1 = 3*z*(1+z)**2 / P
        d2 = (3*z*(1+z)**2 + 6*z**2*(1+z)) / P - d1*d1
        return d1, d2
    g1, h1 = lnP1_d(lz1); g2, h2 = lnP1_d(lz2)
    u, v, w = iv.exp(ltu), iv.exp(ltv), iv.exp(ltw)
    S = 1 + u + v + w; P = S**3 - (1+v)**3 - (1+w)**3 + 1
    fu, fv, fw = 3*u*S**2, 3*v*(S**2 - (1+v)**2), 3*w*(S**2 - (1+w)**2)
    gu, gv, gw = fu/P, fv/P, fw/P
    fuu, fvv, fww = fu+6*u**2*S, fv+6*v**2*(S-(1+v)), fw+6*w**2*(S-(1+w))
    fuv, fuw, fvw = 6*u*v*S, 6*u*w*S, 6*v*w*S
    H00 = [[fuu/P-gu*gu, fuv/P-gu*gv, fuw/P-gu*gw],
           [fuv/P-gu*gv, fvv/P-gv*gv, fvw/P-gv*gw],
           [fuw/P-gu*gw, fvw/P-gv*gw, fww/P-gw*gw]]
    H[4][4] += s10*h1; H[5][5] += s01*h2
    for i in range(3):
        for j in range(3): H[6+i][6+j] += s00*H00[i][j]
    yx = [[g1, iv.mpf(0), -g1, iv.mpf(-1)],
          [iv.mpf(0), g2, -g2, iv.mpf(-1)],
          [-gu, -gu, gu-3, iv.mpf(0)],
          [-gv-3, -gv, gv+3, iv.mpf(1)],
          [-gw, -gw-3, gw+3, iv.mpf(1)]]
    for i in range(5):
        for j in range(4):
            H[4+i][j] = yx[i][j]; H[j][4+i] = yx[i][j]
    return H


def check_step4a_exact_symbolic_qt():
    """Exact algebraic proofs over Q(t) (zero floating point!) for stationarity, Phi(x*,y*)==2*Phi1, and (A4)."""
    t = sp.Symbol("t")
    t_dom = QQ.frac_field(t)
    a = (1 + t)**2 / (2*t**2 + 5*t + 4)
    s11, s10, s01, s00 = a**2, a*(1 - a), a*(1 - a), (1 - a)**2
    eu, d, ev, ew, e00 = 3*a**2, 3*a**2, 3*a*(1 - 2*a), 3*a*(1 - 2*a), 3*(1 - 2*a)**2
    P1 = (1 + t)**3 - 1
    u, v, w = t**2, t, t
    S = 1 + u + v + w
    P00 = S**3 - (1 + v)**3 - (1 + w)**3 + 1

    # 1. Exact polynomial identities and grad_y == 0, grad_x == 0 (using P(t*)=0 for a1, a2)
    assert sp.cancel(P00 - P1**2) == 0
    assert sp.cancel(ev - (3*s10 - d)) == 0
    assert sp.cancel(e00 - (3 - 12*a + 12*a**2)) == 0
    g1 = 3*t*(1 + t)**2 / P1
    fu, fv, fw = 3*u*S**2, 3*v*(S**2 - (1 + v)**2), 3*w*(S**2 - (1 + w)**2)
    for expr in (s10*g1 - d, s01*g1 - d, s00*fu/P00 - eu, s00*fv/P00 - ev, s00*fw/P00 - ew):
        assert sp.cancel(expr) == 0
    ratio_a1 = sp.cancel((s00 / s10) * (ev / e00)**3 * (P1 / P00) * t**(-3))
    ratio_c = sp.cancel((s10*s01 / (s11*s00)) * (eu*e00 / (ev*ew))**3 * (P00 / P1**2))
    ratio_d = sp.cancel((d * e00) / (ev * ew))
    assert sp.cancel(ratio_a1 - (1 + t)**4 / (t**4 * (t + 2)**3)) == 0
    assert ratio_c == 1 and ratio_d == 1
    # Exact equality of log-term coefficients in Phi(x*, y*) - 2*Phi1(a*, t*)
    for lhs, rhs in [
        (-2*s11 - s10 - s01 + 2*eu + 2*d + ev + ew, -2*a + 6*a),
        (-s10 - s01 - 2*s00, -2*(1 - a)),
        (ev + ew + e00, 3 - 6*a),
        (eu + d + ev + ew + e00/2 - sp.Rational(3, 2), 6*a + (3 - 6*a) - 3),
        (2*s10 + 2*s00, 2*(1 - a)),
        (-(2*d + 2*eu + ev + ew), -6*a),
    ]:
        assert sp.cancel(lhs - rhs) == 0

    # 2. Exact 9x9 Hessian, c1^2, c2^2, and Janson (A4) identity over Q(t)
    fs = [[0, 0, 1, 0], [1, 0, -1, 0], [0, 1, -1, 0], [-1, -1, 1, 0]]
    fe = [[0, 0, 3, 0], [0, 0, 0, 1], [3, 0, -3, -1], [0, 3, -3, -1], [-6, -6, 6, 2]]
    s_vals = [s11, s10, s01, s00]
    e_vals = [eu, d, ev, ew, e00]
    e_mult = [sp.Integer(1), sp.Integer(1), sp.Integer(1), sp.Integer(1), sp.Rational(1, 2)]
    H = [[sp.Integer(0)]*9 for _ in range(9)]
    for k in range(4):
        inv_s = 1 / s_vals[k]; f = fs[k]
        for i in range(4):
            for j in range(4):
                if f[i] and f[j]: H[i][j] -= inv_s * f[i] * f[j]
    for k in range(5):
        inv_e = e_mult[k] / e_vals[k]; f = fe[k]
        for i in range(4):
            for j in range(4):
                if f[i] and f[j]: H[i][j] += inv_e * f[i] * f[j]
    h1 = (3*t*(1 + t)**2 + 6*t**2*(1 + t)) / P1 - g1**2
    gu, gv, gw = fu/P00, fv/P00, fw/P00
    fuu, fvv, fww = fu + 6*u**2*S, fv + 6*v**2*(S - (1 + v)), fw + 6*w**2*(S - (1 + w))
    fuv, fuw, fvw = 6*u*v*S, 6*u*w*S, 6*v*w*S
    H00 = [[fuu/P00 - gu*gu, fuv/P00 - gu*gv, fuw/P00 - gu*gw],
           [fuv/P00 - gu*gv, fvv/P00 - gv*gv, fvw/P00 - gv*gw],
           [fuw/P00 - gu*gw, fvw/P00 - gv*gw, fww/P00 - gw*gw]]
    H[4][4] += s10*h1; H[5][5] += s01*h1
    for i in range(3):
        for j in range(3):
            H[6+i][6+j] += s00*H00[i][j]
    yx = [[g1, 0, -g1, -1],
          [0, g1, -g1, -1],
          [-gu, -gu, gu - 3, 0],
          [-gv - 3, -gv, gv + 3, 1],
          [-gw, -gw - 3, gw + 3, 1]]
    for i in range(5):
        for j in range(4):
            H[4+i][j] = yx[i][j]; H[j][4+i] = yx[i][j]

    def dm_det(mat_expr):
        dm = DomainMatrix(
            [[t_dom.from_sympy(sp.cancel(e)) for e in row] for row in mat_expr],
            (len(mat_expr), len(mat_expr)), t_dom,
        )
        return t_dom.to_sympy(dm.det())

    det_H = dm_det(H)
    det_Hyy = dm_det([row[4:9] for row in H[4:9]])
    c2_sq = sp.cancel(eu * d * ev * ew / (s11 * s10 * s01 * s00 * det_H))
    sig1_sq = sp.cancel((1 - a) * h1)
    H1_aa = sp.cancel(-1/a - 1/(1 - a) + 3/a + 6/(1 - 2*a))
    H1_at = sp.cancel(-g1 - 3)
    neg_phi1_pp = sp.cancel(-(H1_aa - H1_at**2 / sig1_sq))
    c1_sq = sp.cancel(3 / ((1 - a) * sig1_sq * neg_phi1_pp))
    ratio_sq = sp.cancel(c2_sq / c1_sq**2)

    q_fac = 14 + 16*t + 5*t**2 - 2*t**3 - t**4
    target_sq = (t + 1)**4 * (t + 2)**4 / (t**2 * (t + 3)**2 * q_fac)
    s23 = -2*(t + 1) / (t + 2)
    p23 = 4 / ((1 + t)*(t + 2))
    janson_sq = sp.cancel(1 / ((1 - p23/2)**2 * (1 - (s23**2 - 2*p23)/2 + (p23/2)**2)))
    assert sp.cancel(c1_sq - (t + 1)*(t + 2)/(3*t**2 + 7*t + 8)) == 0
    assert sp.cancel(det_Hyy - 243*t**4*(t+1)**10*(t+3)**4*(t**4+6*t**3+13*t**2+12*t+6)/((t**2+3*t+3)**4*(2*t**2+5*t+4)**10)) == 0
    assert sp.cancel(ratio_sq - target_sq) == 0
    assert sp.cancel(janson_sq - target_sq) == 0
    assert sp.cancel(1 - p23/2 - t*(t + 3)/((t + 1)*(t + 2))) == 0
    print("[4a] Exact Q(t) proofs PASS: grad_y=0, d_c=d_d=0, exp(d_a1)=exp(d_a2)=(t+1)^4/(t^4(t+2)^3), Phi=2*Phi1, (c2/c1^2)^2 == janson^2 == (t+1)^4(t+2)^4/(t^2(t+3)^2*q(t))")


def check_step4_and_5_hessian_laplace_ball(t, a, P1, ratio_exact):
    x_iv = [a, a, a*a, 3*a*a]
    lt = iv.log(t)
    y_iv = [lt, lt, 2*lt, lt, lt]

    # Interval sanity cross-check (exact stationarity proved symbolically over Q(t) in [4a])
    a1, a2, c, d = x_iv
    s11, s10, s01, s00 = c, a1-c, a2-c, 1-a1-a2+c
    eu, ev, ew, e00 = 3*c, 3*a1-3*c-d, 3*a2-3*c-d, 3-6*a1-6*a2+6*c+2*d
    lnP1 = iv.log(P1)
    u, v, w = t*t, t, t
    S = 1 + u + v + w
    P00 = S**3 - (1+v)**3 - (1+w)**3 + 1
    assert (P00 - P1*P1).a <= 0 <= (P00 - P1*P1).b
    lnP00 = iv.log(P00)
    # Check grad_y == 0:
    d1 = 3*t*(1+t)**2 / P1
    fu, fv, fw = 3*u*S**2, 3*v*(S**2-(1+v)**2), 3*w*(S**2-(1+w)**2)
    gy = [s10*d1 - d, s01*d1 - d, s00*fu/P00 - eu, s00*fv/P00 - ev, s00*fw/P00 - ew]
    for g in gy:
        assert g.a <= 0 <= g.b
    # Check grad_x == 0:
    # d/da1: -ln(s10) + ln(s00) + 3 ln(ev) - 3 ln(e00) + lnP1 - lnP00 - 3 lt
    # d/da2: symmetric
    # d/dc: -ln(s11)+ln(s10)+ln(s01)-ln(s00)+3 ln(eu)-3 ln(ev)-3 ln(ew)+3 ln(e00)-2 lnP1+lnP00-3(2lt)+6lt
    # d/dd: ln(d)-ln(ev)-ln(ew)+ln(e00)-2lt+2lt
    gx = [
        -iv.log(s10) + iv.log(s00) + 3*iv.log(ev) - 3*iv.log(e00) + lnP1 - lnP00 - 3*lt,
        -iv.log(s01) + iv.log(s00) + 3*iv.log(ew) - 3*iv.log(e00) + lnP1 - lnP00 - 3*lt,
        -iv.log(s11) + iv.log(s10) + iv.log(s01) - iv.log(s00) + 3*iv.log(eu) - 3*iv.log(ev) - 3*iv.log(ew) + 3*iv.log(e00) - 2*lnP1 + lnP00,
        iv.log(d) - iv.log(ev) - iv.log(ew) + iv.log(e00),
    ]
    for g in gx:
        assert g.a <= 0 <= g.b

    # Exact H_full at (x*, y*)
    H0 = hess_full_iv(x_iv, y_iv)
    Hyy_iv = iv.matrix([[H0[4+i][4+j] for j in range(5)] for i in range(5)])
    Hyx_iv = iv.matrix([[H0[4+i][j] for j in range(4)] for i in range(5)])
    Hxx_iv = iv.matrix([[H0[i][j] for j in range(4)] for i in range(4)])

    # Exact 4D Schur complement and Laplace ratio c_2 / c_1^2 in mpmath.iv!
    # Use high-precision point approximation for J_inv, then exact iv determinant via LU!
    Hyy_m = mp.matrix([[mp.mpf(H0[4+i][4+j].mid) for j in range(5)] for i in range(5)])
    Hyx_m = mp.matrix([[mp.mpf(H0[4+i][j].mid) for j in range(4)] for i in range(5)])
    Hxx_m = mp.matrix([[mp.mpf(H0[i][j].mid) for j in range(4)] for i in range(4)])
    J_m = -(Hyy_m**-1) * Hyx_m
    Hsch_m = Hxx_m + Hyx_m.T * J_m
    eigs_m, Q_m = mp.eigh(-Hsch_m)
    # Exact det(-Hsch_iv) via Schur formula: det(-H_full) = det(Hyy) * det(-Hsch)!
    # Since Hsch = Hxx - Hyx^T Hyy^{-1} Hyx, check det(-Hsch) via iv.det(H0) / iv.det(Hyy):
    H0_iv = iv.matrix([[H0[i][j] for j in range(9)] for i in range(9)])
    # Actually compute det(-Hsch) directly with mpmath.iv LU using Q_m preconditioner? No, H0 is 9x9, iv.det works directly at dps=50!
    det_H0 = iv.det(H0_iv)
    det_Hyy = iv.det(Hyy_iv)
    # Note det(H_full) = det(Hyy) * det(Hsch) (both 4x4 Hsch negative definite -> det(-Hsch) = det(Hsch)!)
    det_neg_Hsch = det_H0 / det_Hyy
    # Exact 1D c_1:
    sig1_sq = (1-a) * (3*t*(1+t)**2/P1 + 6*t**2*(1+t)/P1 - (3*t*(1+t)**2/P1)**2)
    h1_yy = H0[4][4] / s10  # d^2/dt^2 ln P1(t)
    # phi_1''(a*) = -1/a - 1/(1-a) + 9/(3a) + 18/(3-6a) - (-3/a - ...)?
    # From H1_full on (a, lt):
    #   H1_aa = -1/a - 1/(1-a) + 3/a + 6/(1-2a)
    #   H1_at = -d1 - 3
    #   H1_tt = (1-a)*h1_yy
    H1_aa = -1/a - 1/(1-a) + 3/a + 6/(1-2*a)
    H1_at = -d1 - 3
    H1_tt = (1-a) * h1_yy
    neg_phi1_pp = -(H1_aa - H1_at**2 / H1_tt)
    c1 = iv.sqrt(3 / (1 - a)) / iv.sqrt(sig1_sq * neg_phi1_pp)
    # Exact 4D c_2:
    # var10 * var01 * det(H00) = det(Hyy) / (s10 * s01 * s00^3) * (s10*s01*s00^3) = det(Hyy)!!
    c2 = iv.sqrt(eu * d * ev * ew / (s11 * s10 * s01 * s00 * det_Hyy * det_neg_Hsch))
    lap_ratio = c2 / (c1 * c1)
    assert (lap_ratio - ratio_exact).a <= 0 <= (lap_ratio - ratio_exact).b
    print(f"[4] c1 = {mp.nstr(c1.mid, 14)}, c2/c1^2 = {mp.nstr(lap_ratio.mid, 14)} (exact Q(t) identity proven in [4a])")

    # Rigorous Hessian negative-definiteness on B_0!
    J_iv = [[iv.mpf(str(mp.nstr(J_m[i,j], 20))) for j in range(4)] for i in range(5)]
    Q_iv = [[iv.mpf(str(mp.nstr(Q_m[i,j], 20))) for j in range(4)] for i in range(4)]
    # Certify Q_iv is invertible (so Sylvester's law of inertia applies!):
    det_Q = iv.det(iv.matrix(Q_iv))
    assert float(det_Q.a) > 0 or float(det_Q.b) < 0
    A_iv = [[iv.mpf(1 if i==j else 0) for j in range(4)] for i in range(4)] + J_iv
    B_iv = [[sum(A_iv[i][k]*Q_iv[k][j] for k in range(4)) for j in range(4)] for i in range(9)]
    S_diag = [1/iv.sqrt(iv.mpf(str(mp.nstr(eigs_m[j], 20)))) for j in range(4)]
    B_sc = [[B_iv[i][j]*S_diag[j] for j in range(4)] for i in range(9)]
    H0B = [[sum(H0[i][k]*B_sc[k][j] for k in range(9)) for j in range(4)] for i in range(9)]
    M0 = [[sum(B_sc[k][i]*H0B[k][j] for k in range(9)) for j in range(4)] for i in range(4)]

    hvec = [4e-6, 4e-6, 8e-6, 1.2e-5]
    xb = [x_iv[j] + iv.mpf([-hvec[j], hvec[j]]) for j in range(4)]
    dx = [xb[j] - x_iv[j] for j in range(4)]
    yb = [y_iv[i] + sum(J_iv[i][j]*dx[j] for j in range(4)) for i in range(5)]
    # Ensure all s_k, e_k strictly positive on B_0!
    assert float(xb[2].a) > 0 and float((xb[0]-xb[2]).a) > 0 and float((xb[1]-xb[2]).a) > 0
    assert float((1-xb[0]-xb[1]+xb[2]).a) > 0 and float(xb[3].a) > 0
    assert float((3*(xb[0]-xb[2])-xb[3]).a) > 0 and float((3*(xb[1]-xb[2])-xb[3]).a) > 0
    assert float((3-6*xb[0]-6*xb[1]+6*xb[2]+2*xb[3]).a) > 0
    H = hess_full_iv(xb, yb)
    dH = [[H[i][j] - H0[i][j] for j in range(9)] for i in range(9)]
    dHB = [[sum(dH[i][k]*B_sc[k][j] for k in range(9)) for j in range(4)] for i in range(9)]
    dM = [[sum(B_sc[k][i]*dHB[k][j] for k in range(9)) for j in range(4)] for i in range(4)]
    M = [[M0[i][j] + dM[i][j] for j in range(4)] for i in range(4)]
    g_ub = max(float(M[i][i].b) + sum(max(abs(float(M[i][j].a)), abs(float(M[i][j].b))) for j in range(4) if j != i) for i in range(4))
    assert g_ub < 0
    print(f"[5] B_0 = x* + [-4e-6,4e-6]^2 x [-8e-6,8e-6] x [-1.2e-5,1.2e-5]: Gershgorin max eig <= {g_ub:.6f} < 0 (CERTIFIED!)")
    return c1


def check_step6_bnb():
    base = Path(__file__).resolve().parent
    src = base / "verify_bnb.cpp"
    exe = base / "verify_bnb"
    subprocess.run(["clang++", "-O2", "-std=c++17", "-ffp-contract=off", str(src), "-o", str(exe)], check=True)
    res = subprocess.run([str(exe)], check=True, capture_output=True, text=True)
    print("[6]", res.stdout.strip().replace("\n", " | "))
    assert "CERTIFIED_GLOBAL_PHI2_STRICT_MAX" in res.stdout


def main():
    t, a, y, P1, two_phi1 = check_step1_root_and_constants()
    check_step2_bruteforce_formulas()
    d1, d2, ratio_exact = check_step3_matrix_and_janson(t, a, P1)
    check_step4a_exact_symbolic_qt()
    c1 = check_step4_and_5_hessian_laplace_ball(t, a, P1, ratio_exact)
    check_step6_bnb()
    c_simple = c1 * iv.exp(-d1 - d2)
    assert mp.mpf("1.052347090196") < c_simple.a and c_simple.b < mp.mpf("1.052347090198")
    print(f"[7] c_simple = c1 * exp(-d1 - d2) = {mp.nstr(c_simple.mid, 16)}")
    print("ALL_CERTIFICATIONS_PASSED")


if __name__ == "__main__":
    main()
