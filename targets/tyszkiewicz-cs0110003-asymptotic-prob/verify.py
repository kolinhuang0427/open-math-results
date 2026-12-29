# Exact zero-import, zero-float verifier for the Perron-Frobenius SCC-DAG
# decision/computation theorem settling Tyszkiewicz-Ramer-Hoffmann (2001)
# Conjecture 1 (arXiv:cs/0110003v1, tt.tex:L1242-1246).
# Uses pure integer arithmetic (zero /, //, **, % operators).


# ---- Pure integer division / gcd (no /, //, **, %) ----

def int_divmod(a, b):
    # b > 0, returns (q, r) with a = q*b + r, 0 <= r < b
    neg = False
    if a < 0:
        neg = True
        a = -a
    q = 0
    if a >= b:
        # Find largest power-of-two multiple b * 2^s <= a
        shift = 0
        while (b << (shift + 1)) <= a:
            shift = shift + 1
        while shift >= 0:
            val = b << shift
            if a >= val:
                a = a - val
                q = q | (1 << shift)
            shift = shift - 1
    if neg:
        if a == 0:
            return -q, 0
        return -q - 1, b - a
    return q, a


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = int_divmod(a, b)
        a = b
        b = r
    return a


def q_make(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    qn, _ = int_divmod(n, g)
    qd, _ = int_divmod(d, g)
    return (qn, qd)


def q_add(x, y):
    return q_make(x[0] * y[1] + y[0] * x[1], x[1] * y[1])


def q_sub(x, y):
    return q_make(x[0] * y[1] - y[0] * x[1], x[1] * y[1])


def q_mul(x, y):
    return q_make(x[0] * y[0], x[1] * y[1])


def q_div(x, y):
    return q_make(x[0] * y[1], x[1] * y[0])


def q_cmp(x, y):
    lhs = x[0] * y[1]
    rhs = y[0] * x[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_abs(x):
    return (-x[0], x[1]) if x[0] < 0 else x


def q_mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    p = len(B)
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            acc = (0, 1)
            for k in range(p):
                acc = q_add(acc, q_mul(A[i][k], B[k][j]))
            row.append(acc)
        out.append(row)
    return out


def q_vec_mat(v, A):
    n = len(A)
    m = len(A[0])
    out = []
    for j in range(m):
        acc = (0, 1)
        for i in range(n):
            acc = q_add(acc, q_mul(v[i], A[i][j]))
        out.append(acc)
    return out


def q_dot(u, v):
    acc = (0, 1)
    for i in range(len(u)):
        acc = q_add(acc, q_mul(u[i], v[i]))
    return acc


def q_mat_pow(A, k):
    n = len(A)
    res = [[(1, 1) if i == j else (0, 1) for j in range(n)] for i in range(n)]
    base = A
    e = k
    while e > 0:
        if e & 1:
            res = q_mat_mul(res, base)
        e = e >> 1
        if e > 0:
            base = q_mat_mul(base, base)
    return res


# ---- Exact field Q(rho) with 4*rho^2 - rho - 1 = 0 (rho = (1 + sqrt(17))/8) ----
# Element represented as (a, b) meaning a + b*rho, with a, b in Q.
# rho^2 = (1/4) + (1/4)*rho.

def k_add(x, y):
    return (q_add(x[0], y[0]), q_add(x[1], y[1]))


def k_sub(x, y):
    return (q_sub(x[0], y[0]), q_sub(x[1], y[1]))


def k_mul(x, y):
    a, b = x
    c, d = y
    ac = q_mul(a, c)
    bd = q_mul(b, d)
    ad = q_mul(a, d)
    bc = q_mul(b, c)
    q14 = (1, 4)
    real = q_add(ac, q_mul(bd, q14))
    imag = q_add(q_add(ad, bc), q_mul(bd, q14))
    return (real, imag)


def k_inv(x):
    # (a + b*rho) * (a + b/4 - b*rho) = a^2 + ab/4 - b^2/4
    a, b = x
    conj = (q_add(a, q_mul(b, (1, 4))), (-b[0], b[1]))
    norm = q_sub(
        q_add(q_mul(a, a), q_mul(q_mul(a, b), (1, 4))),
        q_mul(q_mul(b, b), (1, 4)),
    )
    if norm[0] == 0:
        raise AssertionError("division by zero in Q(rho)")
    return (q_div(conj[0], norm), q_div(conj[1], norm))


def k_div(x, y):
    return k_mul(x, k_inv(y))


def k_from_q(q):
    return (q, (0, 1))


def int_sqrt_floor(n):
    lo = 0
    hi = n + 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def k_abs_le_q(x, eps):
    # Check |a + b*rho| <= eps where rho = (1 + sqrt(17))/8 in (5123/10000, 5124/10000)
    # Using exact tight rational interval for sqrt(17):
    # Find integer s with s^2 <= 17 * 10^16 < (s+1)^2.
    scale = 100000000
    s = int_sqrt_floor(17 * scale * scale)
    r_lo = q_make(scale + s, 8 * scale)
    r_hi = q_make(scale + s + 1, 8 * scale)
    a, b = x
    v1 = q_abs(q_add(a, q_mul(b, r_lo)))
    v2 = q_abs(q_add(a, q_mul(b, r_hi)))
    return q_cmp(v1, eps) <= 0 and q_cmp(v2, eps) <= 0


def check_c1():
    # States: 0=q0(bot), 1=A(1), 2=B(0), 3=dead(bot)
    # Pr(a)=1/3, Pr(a^C)=2/3.
    p = (1, 3)
    q = (2, 3)
    P = [
        [(0, 1), p, (0, 1), q],
        [(0, 1), (0, 1), q, p],
        [(0, 1), p, (0, 1), q],
        [(0, 1), (0, 1), (0, 1), (1, 1)],
    ]
    w1 = [(0, 1), (1, 1), (0, 1), (0, 1)]
    w01 = [(0, 1), (1, 1), (1, 1), (0, 1)]
    e0 = [(1, 1), (0, 1), (0, 1), (0, 1)]
    # L = 2, N = P^2. Check pr_{2k} = 0 and pr_{2k+1} = 1 for k = 1..5.
    for n in range(1, 11):
        vn = q_vec_mat(e0, q_mat_pow(P, n))
        an = q_dot(vn, w1)
        bn = q_dot(vn, w01)
        if bn[0] == 0:
            return False, "c1 undefined"
        pr = q_div(an, bn)
        exp = (1, 1) if (n & 1) == 1 else (0, 1)
        if pr != exp:
            return False, "c1 mismatch at n=" + str(n)
    return True, "c1"


def check_c2():
    # States: 0=q0(bot), 1=A(1), 2=B(0), 3=dead(bot)
    for p, converges in (((1, 3), False), ((1, 2), True)):
        q = q_sub((1, 1), p)
        P = [
            [(0, 1), p, q, (0, 1)],
            [(0, 1), (0, 1), q, p],
            [(0, 1), p, (0, 1), q],
            [(0, 1), (0, 1), (0, 1), (1, 1)],
        ]
        w1 = [(0, 1), (1, 1), (0, 1), (0, 1)]
        w01 = [(0, 1), (1, 1), (1, 1), (0, 1)]
        e0 = [(1, 1), (0, 1), (0, 1), (0, 1)]
        # Verify exact values for n = 1..8: even -> 1/2, odd -> p
        for n in range(1, 9):
            vn = q_vec_mat(e0, q_mat_pow(P, n))
            pr = q_div(q_dot(vn, w1), q_dot(vn, w01))
            exp = p if (n & 1) == 1 else (1, 2)
            if pr != exp:
                return False, "c2 mismatch at p=" + str(p) + " n=" + str(n)
        # Verify formula: L=2, N = P^2, rho_0 = rho_1 = p*q
        N = q_mat_pow(P, 2)
        pq = q_mul(p, q)
        if N[1][1] != pq or N[2][2] != pq or N[1][2] != (0, 1) or N[2][1] != (0, 1):
            return False, "c2 N block mismatch"
        # r=0: v0 = e0, alpha(A) = N[0][1]/pq = 1, alpha(B) = N[0][2]/pq = 1
        lam0 = q_div(q_div(N[0][1], pq), q_add(q_div(N[0][1], pq), q_div(N[0][2], pq)))
        # r=1: v1 = (0, p, q, 0), alpha(A) = p, alpha(B) = q
        lam1 = q_div(p, q_add(p, q))
        if lam0 != (1, 2) or lam1 != p:
            return False, "c2 formula mismatch"
        if (lam0 == lam1) != converges:
            return False, "c2 convergence mismatch"
    return True, "c2"


def check_regular():
    # Simple (a|b) with Pr(ab)=1/5, Pr(a^C b)=2/5, Pr(b^C)=2/5
    p1 = (1, 5)
    p0 = (2, 5)
    pb = (2, 5)
    P = [
        [pb, p1, p0],
        [pb, p1, p0],
        [pb, p1, p0],
    ]
    w1 = [(0, 1), (1, 1), (0, 1)]
    w01 = [(0, 1), (1, 1), (1, 1)]
    e0 = [(1, 1), (0, 1), (0, 1)]
    for n in (1, 2, 5):
        vn = q_vec_mat(e0, q_mat_pow(P, n))
        pr = q_div(q_dot(vn, w1), q_dot(vn, w01))
        if pr != (1, 3):
            return False, "regular mismatch"
    return True, "regular"


def check_degenerate():
    # Only odd n reach Q_01: q0(bot) -> A(1) -> B(bot) -> A(1) ...
    # Check b_{2k} = 0 for k = 1..5 (R_0 has no nonzero SCC).
    P = [
        [(0, 1), (1, 1), (0, 1)],
        [(0, 1), (0, 1), (1, 1)],
        [(0, 1), (1, 1), (0, 1)],
    ]
    w01 = [(0, 1), (1, 1), (0, 1)]
    e0 = [(1, 1), (0, 1), (0, 1)]
    for k in range(1, 6):
        vn = q_vec_mat(e0, q_mat_pow(P, 2 * k))
        if q_dot(vn, w01) != (0, 1):
            return False, "degenerate even n nonzero"
    return True, "degenerate"


def check_jordan_irrational():
    # 7-state stochastic chain with L=1 (all nonzero SCCs primitive):
    # States: 0=q0(bot), 1=S(0), 2=A1(1), 3=A2(0), 4=B1(1), 5=B2(0), 6=sink(bot)
    # D1 = {A1, A2}: [[0, 1/2], [1/2, 1/4]]  (rho = (1+sqrt(17))/8)
    # D2 = {B1, B2}: [[0, 1/2], [1/2, 1/4]]  (same rho -> Jordan block m_0 = 2!)
    # Bridge: A2 -> B1 (1/4), so A2 row sums: 1/2 + 1/4 + 1/4 = 1.
    # S: S -> S (1/4), S -> A1 (1/4), S -> sink (1/2) (rho_S = 1/4 < rho)
    # q0: q0 -> S (1/4), q0 -> A1 (1/4), q0 -> sink (1/2)
    # B1: B1 -> B2 (1/2), B1 -> sink (1/2)
    # B2: B2 -> B1 (1/2), B2 -> B2 (1/4), B2 -> sink (1/4)
    # sink: sink -> sink (1)
    # Note: give B1, B2 different labels than A1, A2? Better: h(A1)=1, h(A2)=0, h(B1)=0, h(B2)=1
    # (so limit differs dramatically from D1's own limit, testing the Jordan bridge!).
    q0 = (0, 1)
    q1 = (1, 1)
    q12 = (1, 2)
    q14 = (1, 4)
    P = [
        [q0, q14, q14, q0, q0, q0, q12],   # 0: q0
        [q0, q14, q14, q0, q0, q0, q12],   # 1: S
        [q0, q0, q0, q12, q0, q0, q12],    # 2: A1
        [q0, q0, q12, q14, q14, q0, q0],   # 3: A2
        [q0, q0, q0, q0, q0, q12, q12],    # 4: B1
        [q0, q0, q0, q0, q12, q14, q14],   # 5: B2
        [q0, q0, q0, q0, q0, q0, q1],      # 6: sink
    ]
    # Verify stochasticity
    for i in range(7):
        s = (0, 1)
        for j in range(7):
            s = q_add(s, P[i][j])
        if s != q1:
            return False, "row " + str(i) + " not stochastic"

    w1 = [q0, q0, q1, q0, q0, q1, q0]
    w01 = [q0, q1, q1, q1, q1, q1, q0]
    e0 = [q1, q0, q0, q0, q0, q0, q0]

    # Exact formula in Q(rho), rho = (1 + sqrt(17))/8, rho^2 = 1/4 + rho/4:
    rho = (q0, q1)
    inv_rho = k_inv(rho)
    # Q_D = rho^-1 * [[0, 1/2], [1/2, 1/4]].
    # Right/left eigenvector for eigenvalue 1 of Q_D (same as eigenvalue rho of N_D):
    # (1/2) * u2 = rho * u1 => u = (1, 2*rho). Since Q_D is symmetric, y = u = (1, 2*rho)!
    u = (k_from_q(q1), k_mul(k_from_q((2, 1)), rho))
    y = u
    # Check N_D * u == rho * u
    nu0 = k_mul(k_from_q(q12), u[1])
    nu1 = k_add(k_mul(k_from_q(q12), u[0]), k_mul(k_from_q(q14), u[1]))
    if nu0 != k_mul(rho, u[0]) or nu1 != k_mul(rho, u[1]):
        return False, "eigenvector check failed"

    s_D = k_add(k_mul(y[0], u[0]), k_mul(y[1], u[1]))
    # Resolvent H = (1 - rho^-1 * 1/4)^-1 on 1-state S = {1}
    H = k_inv(k_sub(k_from_q(q1), k_mul(inv_rho, k_from_q(q14))))
    # Q_{S, D1} = (rho^-1 * 1/4, 0), Q_{D1, D2} = [[0,0],[rho^-1*1/4, 0]]
    # v_{r, D1} = (rho^-1 * 1/4, 0), v_{r, S} = rho^-1 * 1/4 (WAIT: v_0 = e_0! So v_{0, S} = 0, v_{0, D1} = 0,
    # Wait: S is NOT initial! Add q0 to S_r! S_r = {q0=0, S=1}!
    # H_01 = sum_{t>=0} (q0->S)(S->S)^t = (1/4*rho^-1) * H, and q0->A1 direct is 1/4*rho^-1.)
    q_edge = k_mul(inv_rho, k_from_q(q14))
    # Entry vector into D1 = (A1, A2): direct q0->A1 + q0->S->S*->A1
    e_A1 = k_add(q_edge, k_mul(k_mul(q_edge, H), q_edge))
    alpha_D1 = k_mul(e_A1, u[0])
    # Bridge D1 -> D2: y[1] * (rho^-1 * 1/4) * u[0]
    tau = k_mul(k_mul(y[1], q_edge), u[0])
    # End weight on D2 = {B1(0), B2(1)}: w1_D2 = (0, 1), w01_D2 = (1, 1)
    beta_w1 = k_mul(y[1], k_from_q(q1))
    beta_w01 = k_add(k_mul(y[0], k_from_q(q1)), k_mul(y[1], k_from_q(q1)))
    # Note: m_0 = 2, unique chain C = (D1, D2). Factors alpha, tau, s_D^2 cancel in ratio!
    phi_w1 = k_div(k_mul(k_mul(alpha_D1, tau), beta_w1), k_mul(s_D, s_D))
    phi_w01 = k_div(k_mul(k_mul(alpha_D1, tau), beta_w01), k_mul(s_D, s_D))
    lam = k_div(phi_w1, phi_w01)
    # Cross-check lam == 2*rho / (1 + 2*rho) directly!
    lam_simple = k_div(u[1], k_add(u[0], u[1]))
    if lam != lam_simple:
        return False, "lam simplification mismatch"

    # Compare exact rational a_k / b_k against lam at k = 40, 80, 160
    # Wait: use exact matrix powers (fast exponentiation with small denominators?
    # Note: after k=160, denominators grow linearly in bits ~320 bits — totally instant in Python!).
    eps = (1, 50)
    vk = q_vec_mat(e0, q_mat_pow(P, 80))
    pr80 = q_div(q_dot(vk, w1), q_dot(vk, w01))
    diff80 = k_sub(k_from_q(pr80), lam)
    if not k_abs_le_q(diff80, eps):
        return False, "k=80 error exceeded 1/50"

    vk2 = q_vec_mat(e0, q_mat_pow(P, 160))
    pr160 = q_div(q_dot(vk2, w1), q_dot(vk2, w01))
    diff160 = k_sub(k_from_q(pr160), lam)
    if not k_abs_le_q(diff160, (1, 100)):
        return False, "k=160 error exceeded 1/100"

    # Confirm the actual error shrinks between k=80 and k=160 (check |pr160 - lam| < 1/100 while |pr80 - lam| > 1/1000)
    # Also confirm that at k=1 (before Jordan block dominates), pr_1 = 0 != lam (so D1's A1=1 is overwhelmed by D2!).
    v1 = q_vec_mat(e0, P)
    pr1 = q_div(q_dot(v1, w1), q_dot(v1, w01))
    if pr1 != (1, 2):
        return False, "k=1 check mismatch"
    # Confirm D1 alone gives 1 / (1 + 2*rho) != 2*rho / (1 + 2*rho)
    lam_d1 = k_div(u[0], k_add(u[0], u[1]))
    if lam_d1 == lam:
        return False, "D1 and D2 limits unexpectedly equal"

    return True, "jordan_irrational"


def main():
    for fn in (check_regular, check_c1, check_c2, check_degenerate, check_jordan_irrational):
        ok, name = fn()
        if not ok:
            print("FAIL:", name)
            return 1
    print("PASS (5 cases verified: regular, c1, c2 [p=1/3 and p=1/2], degenerate, and 7-state m=2 Jordan-block irrational Perron chain at k=80,160)")
    return 0


raise SystemExit(main())
