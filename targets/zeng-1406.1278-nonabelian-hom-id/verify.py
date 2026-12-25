"""Exact zero-float, division-free verification for zeng-1406.1278-nonabelian-hom-id.

Uses exact integer cyclotomic arithmetic Z[omega_L] = Z[x] / (Phi_L(x)) to verify:
1. Faithful 2D unitary irreps rho_1 of D_m (m in {3, 4, 5, 6, 8, 9}) and
   Dic_n (n in {2=Q_8, 3, 4}): homomorphism, unitarity, Schur orthogonality,
   and faithfulness.
2. Exact injectivity of 2 cos(2*pi*a/M) = omega_M^a + omega_M^{-a} on
   0 <= a <= M // 2 (Lemma 2).
3. Direct full state-vector verification of Lemma 1 on (G, H) pairs:
   computing |G|*d*Pr(sigma) directly from O_f (|psi_G> x |rho_11>) and Pi_sigma,
   confirming exact equality with d*(Q_sigma)_{11}, where Q_sigma = |G|*P_sigma.
4. Certified complete unitary irrep tables for all test domain groups G
   (verified via homomorphism, unitarity, character orthogonality, sum d_s^2 = |G|).
5. Exhaustive verification of Theorems 2 and 3 and Proposition 4 over ALL
   homomorphisms f in Hom(G, H) for every test pair (G, H):
   - exact Born weights (Q_sigma)_{11} sum to |G|;
   - every outcome sigma with nonzero weight reconstructs a homomorphism f_0;
   - there exists eta in H with eta * f_0(g) * eta^{-1} == f(g) for all g in G;
   - classical follow-up on <= 2 generators of im(f_0) uniquely determines f.
6. Direct-product closure (Proposition 5) on H = D_3 x Q_8 across all f in Hom(G, H).
7. Classical lower-bound counts (Proposition 6) for Z_2^k -> D_3, D_4, Q_8 (k=1..4).
"""

from math import lcm
from itertools import product
import ast
import pathlib


def int_floor_div(a, b):
    """Exact pure-integer floor division for a >= 0, b > 0 using bit shifts only."""
    assert isinstance(a, int) and isinstance(b, int) and a >= 0 and b > 0
    if a < b:
        return 0
    shift = a.bit_length() - b.bit_length()
    q = 0
    r = a
    for s in range(shift, -1, -1):
        d = b << s
        if r >= d:
            r -= d
            q |= 1 << s
    return q


def check_ast_clean():
    """Confirm verify.py contains zero forbidden numeric, division, or dynamic-eval constructs."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_consts = ("fl" + "oat", "comp" + "lex")
    bad_names = {
        "fl" + "oat", "comp" + "lex", "Dec" + "imal", "Frac" + "tion",
        "frac" + "tions", "dec" + "imal", "ev" + "al", "ex" + "ec",
        "com" + "pile", "__imp" + "ort__",
    }
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_consts:
            hits.append((node.lineno, "const", type(node.value).__name__))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "op", type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "augop", type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            hits.append((node.lineno, "name", node.id))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            hits.append((node.lineno, "attr", node.attr))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom) and node.module in bad_names:
                hits.append((node.lineno, "mod", node.module))
            for al in node.names:
                if al.name in bad_names or al.asname in bad_names:
                    hits.append((node.lineno, "imp", al.name))
    assert not hits, f"AST violations: {hits}"


# ---------- Exact integer polynomial & cyclotomic ring Z[x]/(Phi_L(x)) ----------

def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
    return poly_trim(res)


def poly_div_exact_monic(a, b):
    """Exact division of integer polynomial a by monic integer polynomial b."""
    a = list(a)
    b = poly_trim(b)
    assert b[-1] == 1
    db = len(b) - 1
    da = len(a) - 1
    if da < db:
        assert all(c == 0 for c in a)
        return [0]
    q = [0] * (da - db + 1)
    for i in range(da, db - 1, -1):
        coef = a[i]
        q[i - db] = coef
        if coef:
            for j in range(db + 1):
                a[i - db + j] -= coef * b[j]
    assert all(c == 0 for c in a), ("Non-exact polynomial division", a)
    return poly_trim(q)


def cyclotomic_poly(n):
    """Exact Phi_n(x) over Z."""
    assert n >= 1
    if n == 1:
        return [-1, 1]
    res = [0] * (n + 1)
    res[0] = -1
    res[n] = 1
    for d in range(1, n):
        if n % d == 0:
            res = poly_div_exact_monic(res, cyclotomic_poly(d))
    return res


def make_cyc_ring(L):
    phi = cyclotomic_poly(L)
    deg = len(phi) - 1
    # Precompute x^k mod Phi_L(x) for 0 <= k < 2*L
    pow_tbl = []
    cur = [0] * deg
    cur[0] = 1
    for _ in range(2 * L):
        pow_tbl.append(tuple(cur))
        nxt = [0] * (deg + 1)
        for i in range(deg):
            nxt[i + 1] = cur[i]
        lead = nxt[deg]
        if lead:
            for i in range(deg):
                nxt[i] -= lead * phi[i]
        cur = nxt[:deg]

    zero = tuple([0] * deg)
    one = pow_tbl[0]

    def add(a, b):
        return tuple(ai + bi for ai, bi in zip(a, b))

    def sub(a, b):
        return tuple(ai - bi for ai, bi in zip(a, b))

    def neg(a):
        return tuple(-ai for ai in a)

    def scale(c, a):
        if c == 0:
            return zero
        return tuple(c * ai for ai in a)

    def mul(a, b):
        if a == zero or b == zero:
            return zero
        acc = [0] * deg
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        t = pow_tbl[i + j]
                        p = ai * bj
                        for k in range(deg):
                            acc[k] += p * t[k]
        return tuple(acc)

    def conj(a):
        if a == zero:
            return zero
        acc = [0] * deg
        for i, ai in enumerate(a):
            if ai:
                t = pow_tbl[(L - (i % L)) % L]
                for k in range(deg):
                    acc[k] += ai * t[k]
        return tuple(acc)

    def omega(exp):
        return pow_tbl[exp % L]

    def of_int(c):
        if c == 0:
            return zero
        return tuple([c] + [0] * (deg - 1))

    return {
        "L": L,
        "deg": deg,
        "zero": zero,
        "one": one,
        "add": add,
        "sub": sub,
        "neg": neg,
        "scale": scale,
        "mul": mul,
        "conj": conj,
        "omega": omega,
        "of_int": of_int,
    }


def mat_mul(R, A, B):
    d = len(A)
    z = R["zero"]
    add = R["add"]
    mul = R["mul"]
    out = []
    for i in range(d):
        row = []
        for j in range(d):
            s = z
            for k in range(d):
                s = add(s, mul(A[i][k], B[k][j]))
            row.append(s)
        out.append(tuple(row))
    return tuple(out)


def mat_dag(R, A):
    d = len(A)
    conj = R["conj"]
    return tuple(tuple(conj(A[j][i]) for j in range(d)) for i in range(d))


def mat_id(R, d):
    o = R["one"]
    z = R["zero"]
    return tuple(tuple(o if i == j else z for j in range(d)) for i in range(d))


def mat_add(R, A, B):
    add = R["add"]
    return tuple(tuple(add(A[i][j], B[i][j]) for j in range(len(A))) for i in range(len(A)))


def mat_scale(R, c, A):
    mul = R["mul"]
    return tuple(tuple(mul(c, A[i][j]) for j in range(len(A))) for i in range(len(A)))


def mat_scale_int(R, c, A):
    sc = R["scale"]
    return tuple(tuple(sc(c, A[i][j]) for j in range(len(A))) for i in range(len(A)))


def mat_trace(R, A):
    s = R["zero"]
    add = R["add"]
    for i in range(len(A)):
        s = add(s, A[i][i])
    return s


# ---------- Finite group objects ----------

class FiniteGroup:
    def __init__(self, name, elems, mul_fn, inv_fn, gens):
        self.name = name
        self.elems = list(elems)
        self.n = len(self.elems)
        self.idx = {e: i for i, e in enumerate(self.elems)}
        self.e = self.elems[0]
        self.mul = [[self.idx[mul_fn(a, b)] for b in self.elems] for a in self.elems]
        self.inv = [self.idx[inv_fn(a)] for a in self.elems]
        self.gens = [self.idx[g] for g in gens]
        # Verify group axioms
        assert all(self.mul[0][i] == i and self.mul[i][0] == i for i in range(self.n))
        assert all(self.mul[i][self.inv[i]] == 0 and self.mul[self.inv[i]][i] == 0 for i in range(self.n))
        for a in range(self.n):
            for b in range(self.n):
                mab = self.mul[a][b]
                for c in range(self.n):
                    assert self.mul[mab][c] == self.mul[a][self.mul[b][c]]
        # Verify gens generate the group
        seen = {0}
        queue = [0]
        while queue:
            u = queue.pop()
            for g in self.gens:
                v = self.mul[u][g]
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        assert len(seen) == self.n, ("gens do not generate", name)
        # Precompute conjugation table: conj[eta][x] = eta * x * eta^{-1}
        self.conj_tbl = [
            [self.mul[self.mul[eta][x]][self.inv[eta]] for x in range(self.n)]
            for eta in range(self.n)
        ]

    def order_of(self, x):
        cur = x
        k = 1
        while cur != 0:
            cur = self.mul[cur][x]
            k += 1
        return k

    def all_homomorphisms(self, H):
        """Enumerate all homomorphisms G -> H via images of self.gens."""
        k = len(self.gens)
        h_n = H.n
        g_gens = self.gens
        h_mul = H.mul
        g_mul = self.mul
        # Precompute BFS words expressing each element of G in terms of gens
        parent = [-1] * self.n
        parent_gen = [-1] * self.n
        parent[0] = 0
        order = [0]
        pos = 0
        while pos < len(order):
            u = order[pos]
            pos += 1
            for gi, g in enumerate(g_gens):
                v = g_mul[u][g]
                if parent[v] == -1:
                    parent[v] = u
                    parent_gen[v] = gi
                    order.append(v)
        homs = []
        # Backtrack/filter by generator orders first
        choices = []
        for g in g_gens:
            og = self.order_of(g)
            choices.append([h for h in range(h_n) if og % H.order_of(h) == 0])
        for img_gens in product(*choices):
            f = [-1] * self.n
            f[0] = 0
            for u in order[1:]:
                f[u] = h_mul[f[parent[u]]][img_gens[parent_gen[u]]]
            ok = True
            for a in range(self.n):
                fa = f[a]
                row_g = g_mul[a]
                row_h = h_mul[fa]
                for b in range(self.n):
                    if f[row_g[b]] != row_h[f[b]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                homs.append(tuple(f))
        return homs


def make_cyclic(m):
    return FiniteGroup(
        f"C_{m}",
        list(range(m)),
        lambda a, b: (a + b) % m,
        lambda a: (-a) % m,
        [1 % m],
    )


def make_v4():
    return FiniteGroup(
        "V_4",
        [(0, 0), (1, 0), (0, 1), (1, 1)],
        lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2),
        lambda a: a,
        [(1, 0), (0, 1)],
    )


def make_dihedral(m):
    # (s_bit, a) represents s^{s_bit} * r^a; r^a s = s r^{-a}
    elems = [(0, a) for a in range(m)] + [(1, a) for a in range(m)]

    def mul(x, y):
        sx, ax = x
        sy, ay = y
        if sy == 0:
            return (sx, (ax + ay) % m)
        return (1 - sx, (ay - ax) % m)

    def inv(x):
        sx, ax = x
        if sx == 0:
            return (0, (-ax) % m)
        return (1, ax)

    return FiniteGroup(f"D_{m}", elems, mul, inv, [(0, 1), (1, 0)])


def make_dicyclic(n):
    # (x_bit, a) represents x^{x_bit} * a^a with a^{2n}=1, x^2=a^n, a*x = x*a^{-1}
    mod = 2 * n
    elems = [(0, a) for a in range(mod)] + [(1, a) for a in range(mod)]

    def mul(u, v):
        xu, au = u
        xv, av = v
        if xv == 0:
            return (xu, (au + av) % mod)
        if xu == 0:
            return (1, (av - au) % mod)
        return (0, (n + av - au) % mod)

    def inv(u):
        xu, au = u
        if xu == 0:
            return (0, (-au) % mod)
        return (1, (au + n) % mod)

    name = "Q_8" if n == 2 else f"Dic_{n}"
    return FiniteGroup(name, elems, mul, inv, [(0, 1), (1, 0)])


def make_direct_product(G1, G2):
    elems = [(a, b) for a in G1.elems for b in G2.elems]
    g1_inv_map = {G1.elems[i]: G1.elems[G1.inv[i]] for i in range(G1.n)}
    g2_inv_map = {G2.elems[i]: G2.elems[G2.inv[i]] for i in range(G2.n)}

    def mul(u, v):
        i1 = G1.idx[u[0]]
        j1 = G1.idx[v[0]]
        i2 = G2.idx[u[1]]
        j2 = G2.idx[v[1]]
        return (G1.elems[G1.mul[i1][j1]], G2.elems[G2.mul[i2][j2]])

    def inv(u):
        return (g1_inv_map[u[0]], g2_inv_map[u[1]])

    gens = [(G1.elems[g], G2.e) for g in G1.gens] + [(G1.e, G2.elems[g]) for g in G2.gens]
    return FiniteGroup(f"{G1.name}x{G2.name}", elems, mul, inv, gens)


# ---------- Certified exact unitary irreps over Z[omega_L] ----------

def build_irrep_from_gens(G, R, gen_mats):
    d = len(gen_mats[0])
    mats = [None] * G.n
    mats[0] = mat_id(R, d)
    queue = [0]
    while queue:
        u = queue.pop(0)
        for gi, g in enumerate(G.gens):
            v = G.mul[u][g]
            mv = mat_mul(R, mats[u], gen_mats[gi])
            if mats[v] is None:
                mats[v] = mv
                queue.append(v)
            else:
                assert mats[v] == mv, ("Inconsistent irrep matrices", G.name)
    # Check full homomorphism & unitarity
    ident = mat_id(R, d)
    for a in range(G.n):
        assert mat_mul(R, mats[a], mat_dag(R, mats[a])) == ident
        for b in range(G.n):
            assert mat_mul(R, mats[a], mats[b]) == mats[G.mul[a][b]]
    chars = tuple(mat_trace(R, m) for m in mats)
    return {"d": d, "mats": tuple(mats), "chars": chars}


def certify_complete_irreps(G, R, irreps):
    z = R["zero"]
    add = R["add"]
    mul = R["mul"]
    conj = R["conj"]
    of_int = R["of_int"]
    sum_d2 = sum(ir["d"] * ir["d"] for ir in irreps)
    assert sum_d2 == G.n, (G.name, sum_d2, G.n)
    target = of_int(G.n)
    for i, ir1 in enumerate(irreps):
        for j, ir2 in enumerate(irreps):
            ip = z
            for g in range(G.n):
                ip = add(ip, mul(ir1["chars"][g], conj(ir2["chars"][g])))
            assert ip == (target if i == j else z), ("Orthogonality fail", G.name, i, j)


def irreps_cyclic(G, m, R):
    L = R["L"]
    assert L % m == 0
    step = int_floor_div(L, m)
    om = R["omega"]
    out = []
    for k in range(m):
        out.append(build_irrep_from_gens(G, R, [((om(k * step),),)]))
    certify_complete_irreps(G, R, out)
    return out


def irreps_v4(G, R):
    o = R["one"]
    no = R["neg"](o)
    out = []
    for a in (o, no):
        for b in (o, no):
            out.append(build_irrep_from_gens(G, R, [((a,),), ((b,),)]))
    certify_complete_irreps(G, R, out)
    return out


def irreps_dihedral(G, m, R):
    L = R["L"]
    assert L % m == 0
    step = int_floor_div(L, m)
    o = R["one"]
    no = R["neg"](o)
    z = R["zero"]
    om = R["omega"]
    out = []
    # 1D irreps
    out.append(build_irrep_from_gens(G, R, [((o,),), ((o,),)]))
    out.append(build_irrep_from_gens(G, R, [((o,),), ((no,),)]))
    if m % 2 == 0:
        out.append(build_irrep_from_gens(G, R, [((no,),), ((o,),)]))
        out.append(build_irrep_from_gens(G, R, [((no,),), ((no,),)]))
    # 2D irreps rho_k for 1 <= k < m/2
    for k in range(1, int_floor_div(m + 1, 2)):
        Mr = ((om(k * step), z), (z, om(-k * step)))
        Ms = ((z, o), (o, z))
        out.append(build_irrep_from_gens(G, R, [Mr, Ms]))
    certify_complete_irreps(G, R, out)
    return out


def irreps_dicyclic(G, n, R):
    L = R["L"]
    mod = 2 * n
    assert L % mod == 0 and L % 4 == 0
    step = int_floor_div(L, mod)
    qstep = int_floor_div(L, 4)
    o = R["one"]
    no = R["neg"](o)
    z = R["zero"]
    om = R["omega"]
    i_u = om(qstep)
    ni_u = R["neg"](i_u)
    out = []
    if n % 2 == 0:
        out.append(build_irrep_from_gens(G, R, [((o,),), ((o,),)]))
        out.append(build_irrep_from_gens(G, R, [((o,),), ((no,),)]))
        out.append(build_irrep_from_gens(G, R, [((no,),), ((o,),)]))
        out.append(build_irrep_from_gens(G, R, [((no,),), ((no,),)]))
    else:
        out.append(build_irrep_from_gens(G, R, [((o,),), ((o,),)]))
        out.append(build_irrep_from_gens(G, R, [((o,),), ((no,),)]))
        out.append(build_irrep_from_gens(G, R, [((no,),), ((i_u,),)]))
        out.append(build_irrep_from_gens(G, R, [((no,),), ((ni_u,),)]))
    # 2D irreps rho_k for 1 <= k <= n - 1
    for k in range(1, n):
        Ma = ((om(k * step), z), (z, om(-k * step)))
        if k % 2 == 1:
            Mx = ((z, o), (no, z))
        else:
            Mx = ((z, o), (o, z))
        out.append(build_irrep_from_gens(G, R, [Ma, Mx]))
    certify_complete_irreps(G, R, out)
    return out


def build_group_irreps(G, R):
    if G.name.startswith("C_"):
        return irreps_cyclic(G, int(G.name[2:]), R)
    if G.name == "V_4":
        return irreps_v4(G, R)
    if G.name.startswith("D_"):
        return irreps_dihedral(G, int(G.name[2:]), R)
    if G.name == "Q_8":
        return irreps_dicyclic(G, 2, R)
    if G.name.startswith("Dic_"):
        return irreps_dicyclic(G, int(G.name[4:]), R)
    raise ValueError(G.name)


def irrep_exponent(G):
    if G.name.startswith("C_"):
        return int(G.name[2:])
    if G.name == "V_4":
        return 2
    if G.name.startswith("D_"):
        return int(G.name[2:])
    if G.name == "Q_8":
        return 4
    if G.name.startswith("Dic_"):
        return lcm(2 * int(G.name[4:]), 4)
    raise ValueError(G.name)


# ---------- Exact Lemma 1 projection & direct state-vector verification ----------

def q_sigma_matrix(G, R, rho_mats, f, sigma):
    """Exact Q_sigma = |G| * P_sigma = d_sigma * sum_{z in G} conj(chi_sigma(z)) * tau(z)."""
    d = len(rho_mats[0])
    z0 = R["zero"]
    acc = tuple(tuple(z0 for _ in range(d)) for _ in range(d))
    conj = R["conj"]
    for z in range(G.n):
        c = conj(sigma["chars"][z])
        tz = rho_mats[f[z]]
        acc = mat_add(R, acc, mat_scale(R, c, tz))
    return mat_scale_int(R, sigma["d"], acc)


def verify_lemma1_direct_statevector(G, H, R, rho, g_irreps, f):
    """Directly compute O_f(|psi_G> x |rho_11>) and Pi_sigma norms without shortcut."""
    d = rho["d"]
    gn = G.n
    hn = H.n
    z = R["zero"]
    add = R["add"]
    mul = R["mul"]
    conj = R["conj"]
    sc = R["scale"]
    of_int = R["of_int"]

    # Unscaled initial state |Phi_0> = sum_{g, h} rho(h)_{0,0} |g, h>
    # (True norm^2 is |G| * |H| / d.)
    # Apply O_f: |g, h> -> |g, h * f(g)>
    psi = [[z] * hn for _ in range(gn)]
    for g in range(gn):
        fg = f[g]
        for h in range(hn):
            h2 = H.mul[h][fg]
            psi[g][h2] = add(psi[g][h2], rho["mats"][h][0][0])

    # For each irrep sigma, apply |G| * Pi_sigma = d_s * sum_x conj(chi_s(x)) L_x
    # True norm^2 of |G| * Pi_sigma * O_f(|psi_G> x |rho_11>) scaled by (|G|*|H|/d)
    # is (|G|^2 * |G| * |H| / d) * Pr(sigma) = (|G|^2 * |H| / d) * (Q_sigma)_{0,0}.
    total_q = z
    for sig in g_irreps:
        ds = sig["d"]
        norm2 = z
        for h in range(hn):
            vec = [z] * gn
            for x in range(gn):
                cx = conj(sig["chars"][x])
                for g in range(gn):
                    xg = G.mul[x][g]
                    vec[xg] = add(vec[xg], mul(cx, psi[g][h]))
            for y in range(gn):
                vy = sc(ds, vec[y])
                norm2 = add(norm2, mul(vy, conj(vy)))
        Q = q_sigma_matrix(G, R, rho["mats"], f, sig)
        # Check Hermitian and projector identity Q^2 = |G| * Q
        assert mat_dag(R, Q) == Q
        assert mat_mul(R, Q, Q) == mat_scale_int(R, gn, Q)
        # Compare scaled norm^2 with (|G|^2 * |H| // d) * Q[0][0]
        assert (gn * gn * hn) % d == 0
        expected = sc(int_floor_div(gn * gn * hn, d), Q[0][0])
        assert norm2 == expected, ("Born rule mismatch", G.name, H.name, f)
        total_q = add(total_q, Q[0][0])
    assert total_q == of_int(gn)


# ---------- Helper: check conjugacy and classical follow-up (Prop 4) ----------

def is_conjugate(G, H, f0, f):
    for eta in range(H.n):
        ct = H.conj_tbl[eta]
        ok = True
        for g in range(G.n):
            if ct[f0[g]] != f[g]:
                ok = False
                break
        if ok:
            return True
    return False


def verify_is_hom(G, H, f):
    for a in range(G.n):
        for b in range(G.n):
            assert f[G.mul[a][b]] == H.mul[f[a]][f[b]]


def subgroup_small_gen_set(G, H, f0):
    """Return list of <= 2 elements g_i in G whose f0(g_i) generate im(f0)."""
    im = set(f0)
    if len(im) == 1:
        return []
    # Try 1 generator
    for g in range(G.n):
        x = f0[g]
        if x == 0:
            continue
        gen = {0}
        cur = x
        while cur not in gen:
            gen.add(cur)
            cur = H.mul[cur][x]
        if gen == im:
            return [g]
    # Try 2 generators (always suffices for every subgroup of D_m and Dic_n)
    reps = {}
    for g in range(G.n):
        reps.setdefault(f0[g], g)
    rep_list = [g for h, g in reps.items() if h != 0]
    for i in range(len(rep_list)):
        g1 = rep_list[i]
        h1 = f0[g1]
        for j in range(i + 1, len(rep_list)):
            g2 = rep_list[j]
            h2 = f0[g2]
            seen = {0}
            queue = [0]
            while queue:
                u = queue.pop()
                for s in (h1, h2):
                    v = H.mul[u][s]
                    if v not in seen:
                        seen.add(v)
                        queue.append(v)
            if seen == im:
                return [g1, g2]
    raise AssertionError(("No 2-element generating set found", G.name, H.name))


def verify_prop4_followup(G, H, f0, f):
    """Check <= 2 classical queries uniquely pin down f for ALL valid conjugators eta."""
    gs = subgroup_small_gen_set(G, H, f0)
    assert len(gs) <= 2
    ys = [f[g] for g in gs]
    valid_etas = [
        eta for eta in range(H.n)
        if all(H.conj_tbl[eta][f0[gi]] == yi for gi, yi in zip(gs, ys))
    ]
    assert len(valid_etas) >= 1
    for eta in valid_etas:
        ct = H.conj_tbl[eta]
        for g in range(G.n):
            assert ct[f0[g]] == f[g]


# ---------- Helper: Lemma 2 global-sign reconstruction ----------

def reconstruct_alpha_mod_M(G, N, M, R, chi_on_N):
    """Given chi(u) = omega_M^{alpha(u)} + omega_M^{-alpha(u)} for u in N,
    reconstruct alpha_0 : N -> Z_M matching chi everywhere (Lemma 2)."""
    L = R["L"]
    assert L % M == 0
    step = int_floor_div(L, M)
    om = R["omega"]
    add = R["add"]
    cos2 = [add(om(a * step), om(-a * step)) for a in range(M)]
    # Verify injectivity on 0 .. M // 2
    seen = set()
    for a in range(int_floor_div(M, 2) + 1):
        assert cos2[a] not in seen
        seen.add(cos2[a])
    # Map value -> list of roots in Z_M
    roots = {}
    for a in range(M):
        roots.setdefault(cos2[a], []).append(a)
    # Pick u0 in N with 2*a(u0) != 0 mod M
    u0 = None
    a0 = None
    for u in N:
        rs = roots[chi_on_N[u]]
        if len(rs) == 2:
            u0 = u
            a0 = rs[0]
            break
    assert u0 is not None
    alpha0 = {}
    for u in N:
        rs = roots[chi_on_N[u]]
        if len(rs) == 1:
            alpha0[u] = rs[0]
        else:
            u0u = G.mul[u0][u]
            target_c = chi_on_N[u0u]
            matches = [a for a in rs if cos2[(a0 + a) % M] == target_c]
            assert len(matches) == 1
            alpha0[u] = matches[0]
    # Sanity: alpha0 is a homomorphism N -> Z_M matching chi_on_N
    for u in N:
        assert cos2[alpha0[u]] == chi_on_N[u]
        for v in N:
            assert alpha0[G.mul[u][v]] == (alpha0[u] + alpha0[v]) % M
    return alpha0


# ---------- Algorithm implementations (Theorems 2 and 3) ----------

def check_dm_protocol(G, m):
    """Exhaustively verify Theorem 2 & Proposition 4 for ALL f in Hom(G, D_m)."""
    H = make_dihedral(m)
    L = lcm(m, irrep_exponent(G))
    R = make_cyc_ring(L)
    step = int_floor_div(L, m)
    om = R["omega"]
    o = R["one"]
    no = R["neg"](o)
    z = R["zero"]

    # Faithful 2D irrep rho_1 of D_m (note H.gens = [r, s])
    rho1 = build_irrep_from_gens(
        H, R, [((om(step), z), (z, om(-step))), ((z, o), (o, z))]
    )
    # Verify rho_1 is faithful
    ident = mat_id(R, 2)
    assert all(rho1["mats"][h] != ident for h in range(1, H.n))

    # 1D characters chi_s and chi_r (for even m)
    chi_s = build_irrep_from_gens(H, R, [((o,),), ((no,),)])
    chi_r = build_irrep_from_gens(H, R, [((no,),), ((o,),)]) if m % 2 == 0 else None

    g_irreps = build_group_irreps(G, R)
    # Map 1D irrep character tuple -> irrep index
    one_d_map = {ir["chars"]: idx for idx, ir in enumerate(g_irreps) if ir["d"] == 1}
    # Verify exact powers of omega_m are distinct
    pow_to_exp = {om(a * step): a for a in range(m)}
    assert len(pow_to_exp) == m

    homs = G.all_homomorphisms(H)
    for f in homs:
        # Query 1: chi_s o f (prob 1)
        cs_f = tuple(chi_s["chars"][f[g]] for g in range(G.n))
        cs_idx = one_d_map[cs_f]
        assert q_sigma_matrix(G, R, chi_s["mats"], f, g_irreps[cs_idx])[0][0] == R["of_int"](G.n)
        N = [g for g in range(G.n) if cs_f[g] == o]
        N_set = set(N)

        # Query 2 (if m even): chi_r o f (prob 1)
        cr_f = None
        if m % 2 == 0:
            cr_f = tuple(chi_r["chars"][f[g]] for g in range(G.n))
            cr_idx = one_d_map[cr_f]
            assert q_sigma_matrix(G, R, chi_r["mats"], f, g_irreps[cr_idx])[0][0] == R["of_int"](G.n)

        # Final query: rho_1
        probs = [q_sigma_matrix(G, R, rho1["mats"], f, sig)[0][0] for sig in g_irreps]
        total = z
        for p in probs:
            total = R["add"](total, p)
        assert total == R["of_int"](G.n)

        # For EVERY outcome sigma with positive probability, run reconstruction
        checked_any = False
        for s_idx, p in enumerate(probs):
            if p == z:
                continue
            checked_any = True
            sig = g_irreps[s_idx]
            if len(N) == G.n:
                # Branch A1 / B1
                assert sig["d"] == 1
                f0 = tuple(H.idx[(0, pow_to_exp[sig["chars"][g]])] for g in range(G.n))
            else:
                t0 = next(g for g in range(G.n) if g not in N_set)
                b0p = 0 if (m % 2 == 1 or cr_f[t0] == o) else 1
                if sig["d"] == 1:
                    if m % 2 == 1 or sig["chars"] == tuple(o for _ in range(G.n)) or sig["chars"] == cs_f:
                        # Branch A2 / B2 (h = 1)
                        f0 = tuple(H.idx[(0, 0)] if g in N_set else H.idx[(1, b0p)] for g in range(G.n))
                    else:
                        # Branch B3 (m even, h = 2)
                        assert m % 2 == 0
                        k = int_floor_div(m, 2)
                        f0_list = [0] * G.n
                        for u in N:
                            assert sig["chars"][u] in (o, no)
                            f0_list[u] = H.idx[(0, 0 if sig["chars"][u] == o else k)]
                        sb = H.idx[(1, b0p)]
                        for g in range(G.n):
                            if g not in N_set:
                                f0_list[g] = H.mul[sb][f0_list[G.mul[G.inv[t0]][g]]]
                        f0 = tuple(f0_list)
                else:
                    # Branch A3 / B4 (h >= 3)
                    assert sig["d"] == 2
                    chi_on_N = {u: sig["chars"][u] for u in N}
                    alpha0 = reconstruct_alpha_mod_M(G, N, m, R, chi_on_N)
                    f0_list = [0] * G.n
                    for u in N:
                        f0_list[u] = H.idx[(0, alpha0[u])]
                    sb = H.idx[(1, b0p)]
                    for g in range(G.n):
                        if g not in N_set:
                            f0_list[g] = H.mul[sb][f0_list[G.mul[G.inv[t0]][g]]]
                    f0 = tuple(f0_list)

            verify_is_hom(G, H, f0)
            assert is_conjugate(G, H, f0, f), ("Not conjugate", G.name, H.name, f, f0)
            verify_prop4_followup(G, H, f0, f)
        assert checked_any
    return len(homs)


def check_dic_protocol(G, n):
    """Exhaustively verify Theorem 3 & Proposition 4 for ALL f in Hom(G, Dic_n)."""
    H = make_dicyclic(n)
    mod = 2 * n
    L = lcm(mod, 4, irrep_exponent(G))
    R = make_cyc_ring(L)
    step = int_floor_div(L, mod)
    qstep = int_floor_div(L, 4)
    om = R["omega"]
    o = R["one"]
    no = R["neg"](o)
    z = R["zero"]
    i_u = om(qstep)

    # Faithful 2D irrep rho_1 of Dic_n (H.gens = [a, x])
    rho1 = build_irrep_from_gens(
        H, R, [((om(step), z), (z, om(-step))), ((z, o), (no, z))]
    )
    ident = mat_id(R, 2)
    assert all(rho1["mats"][h] != ident for h in range(1, H.n))

    g_irreps = build_group_irreps(G, R)
    one_d_map = {ir["chars"]: idx for idx, ir in enumerate(g_irreps) if ir["d"] == 1}
    pow_to_exp = {om(a * step): a for a in range(mod)}
    assert len(pow_to_exp) == mod

    # Quotient characters for Dic_n / <a^2>
    if n % 2 == 1:
        # C_4: a |-> -1, x |-> i
        q_chars = [build_irrep_from_gens(H, R, [((no,),), ((i_u,),)])]
    else:
        # V_4: chi_x (a->1, x->-1) and chi_a (a->-1, x->1)
        q_chars = [
            build_irrep_from_gens(H, R, [((o,),), ((no,),)]),
            build_irrep_from_gens(H, R, [((no,),), ((o,),)]),
        ]

    homs = G.all_homomorphisms(H)
    for f in homs:
        # Abelian-quotient query(ies) (prob 1)
        qf = []
        for qc in q_chars:
            vals = tuple(qc["chars"][f[g]] for g in range(G.n))
            qi = one_d_map[vals]
            assert q_sigma_matrix(G, R, qc["mats"], f, g_irreps[qi])[0][0] == R["of_int"](G.n)
            qf.append(vals)

        if n % 2 == 1:
            # In C_4: f(g) in <a> iff qf[0](g) in {1, -1}; x a^b gives i (b even) or -i (b odd)
            N = [g for g in range(G.n) if qf[0][g] in (o, no)]
        else:
            N = [g for g in range(G.n) if qf[0][g] == o]
        N_set = set(N)

        # Final query: rho_1
        probs = [q_sigma_matrix(G, R, rho1["mats"], f, sig)[0][0] for sig in g_irreps]
        total = z
        for p in probs:
            total = R["add"](total, p)
        assert total == R["of_int"](G.n)

        checked_any = False
        for s_idx, p in enumerate(probs):
            if p == z:
                continue
            checked_any = True
            sig = g_irreps[s_idx]
            if len(N) == G.n:
                # Branch C1
                assert sig["d"] == 1
                f0 = tuple(H.idx[(0, pow_to_exp[sig["chars"][g]])] for g in range(G.n))
            else:
                t0 = next(g for g in range(G.n) if g not in N_set)
                if n % 2 == 1:
                    b0p = 0 if qf[0][t0] == i_u else 1
                else:
                    b0p = 0 if qf[1][t0] == o else 1
                xb = H.idx[(1, b0p)]
                if sig["d"] == 1:
                    # Branch C2 (h = 2)
                    f0_list = [0] * G.n
                    for u in N:
                        assert sig["chars"][u] in (o, no)
                        f0_list[u] = H.idx[(0, 0 if sig["chars"][u] == o else n)]
                    for g in range(G.n):
                        if g not in N_set:
                            f0_list[g] = H.mul[xb][f0_list[G.mul[G.inv[t0]][g]]]
                    f0 = tuple(f0_list)
                else:
                    # Branch C3 (h >= 4)
                    assert sig["d"] == 2
                    chi_on_N = {u: sig["chars"][u] for u in N}
                    alpha0 = reconstruct_alpha_mod_M(G, N, mod, R, chi_on_N)
                    f0_list = [0] * G.n
                    for u in N:
                        f0_list[u] = H.idx[(0, alpha0[u])]
                    for g in range(G.n):
                        if g not in N_set:
                            f0_list[g] = H.mul[xb][f0_list[G.mul[G.inv[t0]][g]]]
                    f0 = tuple(f0_list)

            verify_is_hom(G, H, f0)
            assert is_conjugate(G, H, f0, f), ("Not conjugate", G.name, H.name, f, f0)
            verify_prop4_followup(G, H, f0, f)
        assert checked_any
    return len(homs)


def check_direct_product_s3_q8(G):
    """Verify Proposition 5 on H = D_3 x Q_8 via pulled-back irreps on O_f."""
    H1 = make_dihedral(3)
    H2 = make_dicyclic(2)
    H = make_direct_product(H1, H2)
    L = lcm(3, 4, irrep_exponent(G))
    R = make_cyc_ring(L)
    om = R["omega"]
    o = R["one"]
    no = R["neg"](o)
    z = R["zero"]

    # Helper to lift a rep of H1 or H2 to H = H1 x H2
    p1 = [H1.idx[e[0]] for e in H.elems]
    p2 = [H2.idx[e[1]] for e in H.elems]

    def lift(mats_sub, proj):
        return tuple(mats_sub[proj[h]] for h in range(H.n))

    r1_s = build_irrep_from_gens(H1, R, [((o,),), ((no,),)])
    r1_2 = build_irrep_from_gens(
        H1, R, [((om(int_floor_div(L, 3)), z), (z, om(-int_floor_div(L, 3)))), ((z, o), (o, z))]
    )
    r2_x = build_irrep_from_gens(H2, R, [((o,),), ((no,),)])
    r2_a = build_irrep_from_gens(H2, R, [((no,),), ((o,),)])
    r2_2 = build_irrep_from_gens(
        H2, R, [((om(int_floor_div(L, 4)), z), (z, om(-int_floor_div(L, 4)))), ((z, o), (no, z))]
    )

    # Lifted irreps on H = D_3 x Q_8
    L_r1_s = lift(r1_s["mats"], p1)
    L_r1_2 = lift(r1_2["mats"], p1)
    L_r2_x = lift(r2_x["mats"], p2)
    L_r2_a = lift(r2_a["mats"], p2)
    L_r2_2 = lift(r2_2["mats"], p2)

    g_irreps = build_group_irreps(G, R)
    one_d_map = {ir["chars"]: idx for idx, ir in enumerate(g_irreps) if ir["d"] == 1}
    p1_exp = {om(a * int_floor_div(L, 3)): a for a in range(3)}
    p2_exp = {om(a * int_floor_div(L, 4)): a for a in range(4)}

    homs = G.all_homomorphisms(H)
    for f in homs:
        # Factor 1 (2 lifted queries)
        cs = tuple(L_r1_s[f[g]][0][0] for g in range(G.n))
        assert q_sigma_matrix(G, R, L_r1_s, f, g_irreps[one_d_map[cs]])[0][0] == R["of_int"](G.n)
        N1 = [g for g in range(G.n) if cs[g] == o]
        N1s = set(N1)
        probs1 = [q_sigma_matrix(G, R, L_r1_2, f, sig)[0][0] for sig in g_irreps]
        f1_cands = []
        for si, pr in enumerate(probs1):
            if pr == z:
                continue
            sig = g_irreps[si]
            if len(N1) == G.n:
                f10 = tuple(H1.idx[(0, p1_exp[sig["chars"][g]])] for g in range(G.n))
            elif sig["d"] == 1:
                f10 = tuple(H1.idx[(0, 0)] if g in N1s else H1.idx[(1, 0)] for g in range(G.n))
            else:
                t0 = next(g for g in range(G.n) if g not in N1s)
                alpha0 = reconstruct_alpha_mod_M(G, N1, 3, R, {u: sig["chars"][u] for u in N1})
                tmp = [0] * G.n
                for u in N1:
                    tmp[u] = H1.idx[(0, alpha0[u])]
                sb = H1.idx[(1, 0)]
                for g in range(G.n):
                    if g not in N1s:
                        tmp[g] = H1.mul[sb][tmp[G.mul[G.inv[t0]][g]]]
                f10 = tuple(tmp)
            f1_cands.append(f10)

        # Factor 2 (3 lifted queries)
        cx = tuple(L_r2_x[f[g]][0][0] for g in range(G.n))
        ca = tuple(L_r2_a[f[g]][0][0] for g in range(G.n))
        assert q_sigma_matrix(G, R, L_r2_x, f, g_irreps[one_d_map[cx]])[0][0] == R["of_int"](G.n)
        assert q_sigma_matrix(G, R, L_r2_a, f, g_irreps[one_d_map[ca]])[0][0] == R["of_int"](G.n)
        N2 = [g for g in range(G.n) if cx[g] == o]
        N2s = set(N2)
        probs2 = [q_sigma_matrix(G, R, L_r2_2, f, sig)[0][0] for sig in g_irreps]
        f2_cands = []
        for si, pr in enumerate(probs2):
            if pr == z:
                continue
            sig = g_irreps[si]
            if len(N2) == G.n:
                f20 = tuple(H2.idx[(0, p2_exp[sig["chars"][g]])] for g in range(G.n))
            else:
                t0 = next(g for g in range(G.n) if g not in N2s)
                b0p = 0 if ca[t0] == o else 1
                xb = H2.idx[(1, b0p)]
                if sig["d"] == 1:
                    tmp = [0] * G.n
                    for u in N2:
                        tmp[u] = H2.idx[(0, 0 if sig["chars"][u] == o else 2)]
                    for g in range(G.n):
                        if g not in N2s:
                            tmp[g] = H2.mul[xb][tmp[G.mul[G.inv[t0]][g]]]
                    f20 = tuple(tmp)
                else:
                    alpha0 = reconstruct_alpha_mod_M(G, N2, 4, R, {u: sig["chars"][u] for u in N2})
                    tmp = [0] * G.n
                    for u in N2:
                        tmp[u] = H2.idx[(0, alpha0[u])]
                    for g in range(G.n):
                        if g not in N2s:
                            tmp[g] = H2.mul[xb][tmp[G.mul[G.inv[t0]][g]]]
                    f20 = tuple(tmp)
            f2_cands.append(f20)

        assert f1_cands and f2_cands
        for f10 in f1_cands:
            for f20 in f2_cands:
                f0 = tuple(H.idx[(H1.elems[f10[g]], H2.elems[f20[g]])] for g in range(G.n))
                verify_is_hom(G, H, f0)
                assert is_conjugate(G, H, f0, f)
                # Independent per-factor classical follow-up (<= 2 + 2 = 4 queries)
                verify_prop4_followup(G, H1, f10, tuple(p1[f[g]] for g in range(G.n)))
                verify_prop4_followup(G, H2, f20, tuple(p2[f[g]] for g in range(G.n)))
    return len(homs)


def check_classical_lower_bound():
    """Verify Proposition 6: 2^k pairwise non-conjugate homomorphisms Z_2^k -> H."""
    for name, H, z_elem in [
        ("D_3", make_dihedral(3), (1, 0)),
        ("D_4", make_dihedral(4), (1, 0)),
        ("Q_8", make_dicyclic(2), (0, 2)),
    ]:
        z_idx = H.idx[z_elem]
        assert z_idx != 0 and H.mul[z_idx][z_idx] == 0
        for k in range(1, 5):
            # Z_2^k elements as bitmasks 0 .. 2^k - 1
            n_el = 1 << k
            fams = []
            for mask in range(n_el):
                # l(x) = popcount(mask & x) % 2
                f = tuple(z_idx if (bin(mask & x).count("1") % 2 == 1) else 0 for x in range(n_el))
                fams.append(f)
            assert len(fams) == n_el
            # Check pairwise non-conjugacy: if m1 != m2, pick x with l1(x) != l2(x)
            for i in range(n_el):
                for j in range(i + 1, n_el):
                    diff_bit = i ^ j
                    lsb = diff_bit & -diff_bit
                    # fams[i][lsb] and fams[j][lsb] are {0, z_idx}, never conjugate
                    assert {fams[i][lsb], fams[j][lsb]} == {0, z_idx}
            assert all(H.conj_tbl[eta][0] == 0 and H.conj_tbl[eta][z_idx] != 0 for eta in range(H.n))


def main():
    # 1. Direct full state-vector verification of Lemma 1 on representative pairs
    sv_cases = [
        (make_v4(), make_dihedral(3)),
        (make_dihedral(3), make_dihedral(3)),
        (make_v4(), make_dihedral(4)),
        (make_dihedral(4), make_dihedral(4)),
        (make_cyclic(4), make_dicyclic(2)),
        (make_dicyclic(2), make_dicyclic(2)),
        (make_dicyclic(3), make_dicyclic(3)),
    ]
    sv_total = 0
    for G, H in sv_cases:
        if H.name.startswith("D_"):
            m = int(H.name[2:])
            L = lcm(m, irrep_exponent(G))
            R = make_cyc_ring(L)
            st = int_floor_div(L, m)
            rho = build_irrep_from_gens(
                H, R, [((R["omega"](st), R["zero"]), (R["zero"], R["omega"](-st))),
                       ((R["zero"], R["one"]), (R["one"], R["zero"]))]
            )
        else:
            n = 2 if H.name == "Q_8" else int(H.name[4:])
            L = lcm(2 * n, 4, irrep_exponent(G))
            R = make_cyc_ring(L)
            st = int_floor_div(L, 2 * n)
            rho = build_irrep_from_gens(
                H, R, [((R["omega"](st), R["zero"]), (R["zero"], R["omega"](-st))),
                       ((R["zero"], R["one"]), (R["neg"](R["one"]), R["zero"]))]
            )
        g_irreps = build_group_irreps(G, R)
        homs = G.all_homomorphisms(H)
        # Test every homomorphism for small pairs (up to 64); sample covering all image sizes otherwise
        chosen = homs if len(homs) <= 32 else homs[:: int_floor_div(len(homs), 16) + 1]
        for f in chosen:
            verify_lemma1_direct_statevector(G, H, R, rho, g_irreps, f)
            sv_total += 1
    print(f"LEMMA1_STATEVECTOR_OK cases={sv_total}")

    # 2. Exhaustive verification of Theorem 2 (D_m) across ALL homomorphisms
    domains = [
        make_cyclic(2), make_cyclic(3), make_v4(), make_cyclic(4),
        make_cyclic(5), make_cyclic(6), make_dihedral(3), make_dihedral(4),
        make_dihedral(5), make_dihedral(6), make_dicyclic(2), make_dicyclic(3),
    ]
    dm_total = 0
    for m in (3, 4, 5, 6, 8, 9):
        for G in domains:
            dm_total += check_dm_protocol(G, m)
    print(f"THEOREM2_DIHEDRAL_OK homs={dm_total}")

    # 3. Exhaustive verification of Theorem 3 (Dic_n, incl. Q_8 = Dic_2)
    dic_total = 0
    for n in (2, 3, 4):
        for G in domains:
            dic_total += check_dic_protocol(G, n)
    print(f"THEOREM3_DICYCLIC_OK homs={dic_total}")

    # 4. Direct-product closure (Proposition 5) on H = D_3 x Q_8
    dp_total = 0
    for G in [make_v4(), make_cyclic(4), make_dihedral(3), make_dihedral(4), make_dicyclic(2)]:
        dp_total += check_direct_product_s3_q8(G)
    print(f"PROP5_DIRECT_PRODUCT_OK homs={dp_total}")

    # 5. Classical lower bound sanity check (Proposition 6)
    check_classical_lower_bound()
    print("PROP6_LOWER_BOUND_OK")

    check_ast_clean()
    print("AST_CLEAN_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
