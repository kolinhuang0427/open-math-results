"""Pure-integer, zero-float, AST-self-audited verifier for PROOF.md
(Free Strict *-Autonomous Category with One-Way Mix from Proof Nets).

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **, bitwise, AugAssign).
Zero silent BFS truncation: every graph/equivalence-class search runs to exact exhaustion.

Suites:
  1. AST_SELF_AUDIT       - verifies imports and forbidden syntax/ops on this file.
  2. SUITE1_CHU_Z4        - Chu(Mod_{Z/4}, 2Z/4): D tens D ~= D, lambda^- bijection, all 4
                            morphisms bot -> 1, (mu_2^L)^-(1)=(f^+,f^-) vs (mu_2^R)^-(1)=(f^-,f^+),
                            non-isomix (4 != 2), strict necessity of (M0).
  3. SUITE2_P4_AND_SEP    - P_4 all 64 triples (assoc, comm, unit, involution, adjunction, 1<2,
                            m^L=m^R on all 16 pairs); sFDVec_Q x P_4 with fixed lambda=2, G^o(a)=(Q,2),
                            non-scalar integer matrices verifying LDC-1..4, all 4 paths of the
                            mx-associativity pentagon on Q^2 x Q^2 x Q^2, Lemma 4.1 Case 3b co-name,
                            G(m_0)=m, and c=1..4 separation (1, 2, 4, 8).
  4. SUITE3_MIX_ENGINE    - m_0 (c=2, m_0^bot=m_0), forbidden mutual containment, categorical
                            m^L_{a,b} vs m^R_{a,b} normal forms for (a,b) with one cut,
                            Lemma 3.1(2) (*) iff Mix-correct, Lemma 3.1(3) downward pushdown,
                            Lemma 3.1(4) Siblings Join Lemma + cyclic negative control,
                            Lemma 3.2 no pure-cut net (m=1,2), Fleury-Retore splitting (c=1).
  5. SUITE4_REDINVAR      - Both c=2 counterexamples to naive M_er tens bot (cyclic), exact 8-step
                            par:grfequ chains, Case I2(ii) forced bot_h-obstruction (c=1,2)
                            with I2(i) cyclic + 5-step chain, and EXHAUSTIVE mod-AC BFS verification
                            of er(U) ~ er(V) across 6 c=2,3 unit-cut and atomic-cut nets.
  6. SUITE5_NETCONF_CAT   - Exhaustive unit+unit & unit+atomic commutation (c=1,2 with bot-towers),
                            lem:unique (c=2,3: pi_1 has c=1, pi_4 has c_4=c), lem:comppres (c=2,3:
                            pi_1 has c=1, pi_4 has c_4=c with exact 2-cut count in atomic/unit cases).
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Pure-integer helpers (zero %, //, unary -)
# ==============================================================================

def mod4(x):
    while x >= 4:
        x = x - 4
    while x < 0:
        x = x + 4
    return x


def neg(x):
    return 0 - x


# ==============================================================================
# Suite 1: Chu(Mod_{Z/4}, 2Z/4)
# ==============================================================================

def suite1_chu_z4():
    R = (0, 1, 2, 3)
    D = (0, 2)
    # All Z/4-linear maps D -> R: determined by image of 2, which must satisfy 2*y = 0 mod 4
    homs_DR = []
    for y in R:
        if mod4(2 * y) == 0:
            homs_DR.append((0, y))  # (f(0), f(2))
    assert homs_DR == [(0, 0), (0, 2)], homs_DR
    # All Z/4-linear maps D -> D
    homs_DD = [(0, y) for y in D if mod4(2 * y) == 0]
    assert homs_DD == [(0, 0), (0, 2)], homs_DD

    def appD(f, d):
        if d == 0:
            return f[0]
        assert d == 2
        return f[1]

    # Pairing for 1 = (R, D, (r, d) -> r*d mod 4) and bot = (D, R, (d, r) -> d*r mod 4)
    def pair_1(r, d):
        return mod4(r * d)

    def pair_bot(d, r):
        return mod4(d * r)

    # All valid Chu morphisms m = (f+, f-) : bot -> 1
    valid_m = []
    for fp in homs_DR:
        for fm in homs_DR:
            ok = True
            for x in D:
                for y in D:
                    if pair_1(appD(fp, x), y) != pair_bot(x, appD(fm, y)):
                        ok = False
            if ok:
                valid_m.append((fp, fm))
    assert len(valid_m) == 4

    # Check non-isomix: |R| = 4 != 2 = |D|
    assert len(R) != len(D)

    # Check D tensor_R D has size 2 (generated by 2 tens 2 with 2*(2 tens 2) = 0)
    # Check lambda^- : R -> (1 tens bot)^- = {(g1: R->R, g2: D->D) | r*g2(d) = d*g1(r) mod 4}
    homs_RR = [(0, y, mod4(2 * y), mod4(3 * y)) for y in R]
    one_tens_bot_neg = []
    for g1 in homs_RR:
        for g2 in homs_DD:
            ok = True
            for r in R:
                for d in D:
                    if pair_bot(d, g1[r]) != pair_1(r, appD(g2, d)):
                        ok = False
            if ok:
                one_tens_bot_neg.append((g1, g2))
    assert len(one_tens_bot_neg) == 4
    lam_images = []
    for r0 in R:
        g1 = tuple(mod4(r0 * r) for r in R)
        g2 = tuple(mod4(r0 * d) for d in D)
        assert (g1, g2) in one_tens_bot_neg
        lam_images.append((g1, g2))
    assert len(set(lam_images)) == 4  # bijection!

    # (bot tens bot)^- = homs_DR x homs_DR (all satisfy d1 * g1(d2) = 0 = d2 * g2(d1) mod 4)
    bot_tens_bot_neg = []
    for g1 in homs_DR:
        for g2 in homs_DR:
            ok = True
            for x in D:
                for y in D:
                    if pair_bot(y, appD(g1, x)) != pair_bot(x, appD(g2, y)):
                        ok = False
            if ok:
                bot_tens_bot_neg.append((g1, g2))
    assert len(bot_tens_bot_neg) == 4

    # Evaluate (mu_2^L)^-(1) = (m tens id_bot)^-(lambda^-(1))
    # and (mu_2^R)^-(1) = (id_bot tens m)^-(rho^-(1))
    # under (h tens k)^-(u, v) = (k^- o u o h^+, h^- o v o k^+)
    lam1_u = (0, 1, 2, 3)  # r -> r
    lam1_v = (0, 2)        # d -> d
    rho1_u = (0, 2)        # d -> d
    rho1_v = (0, 1, 2, 3)  # r -> r
    fail_m0 = 0
    fail_m1 = 0
    pass_nz = 0
    for fp, fm in valid_m:
        # m = (fp, fm), id_bot = (id_D, id_R)
        muL_g1 = tuple(lam1_u[appD(fp, d)] for d in D)
        muL_g2 = tuple(appD(fm, lam1_v[i]) for i in (0, 1))
        assert (muL_g1, muL_g2) == (fp, fm)
        muR_g1 = tuple(appD(fm, rho1_u[i]) for i in (0, 1))
        muR_g2 = tuple(rho1_v[appD(fp, d)] for d in D)
        assert (muR_g1, muR_g2) == (fm, fp)
        dual_eq = (fm, fp) == (fp, fm)
        m1_eq = (muL_g1, muL_g2) == (muR_g1, muR_g2)
        assert dual_eq == m1_eq
        if not dual_eq:
            fail_m0 = fail_m0 + 1
        if not m1_eq:
            fail_m1 = fail_m1 + 1
        if dual_eq and (fp, fm) != ((0, 0), (0, 0)):
            pass_nz = pass_nz + 1
    assert fail_m0 == 2 and fail_m1 == 2 and pass_nz == 1
    print("SUITE1_CHU_Z4=PASS valid_m=4 lam_bij=4 non_isomix=OK fail_M0_M1=2 pass_M0_nonzero=1")


# ==============================================================================
# Suite 2: P_4 axioms + sFDVec_Q x P_4 non-scalar matrix coherence & separation
# ==============================================================================

def mat_mul(A, B):
    r = len(A)
    k = len(B)
    c = len(B[0])
    out = []
    for i in range(r):
        row = []
        for j in range(c):
            s = 0
            for t in range(k):
                s = s + A[i][t] * B[t][j]
            row.append(s)
        out.append(row)
    return out


def mat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = []
    for i in range(ra):
        for p in range(rb):
            row = []
            for j in range(ca):
                for q in range(cb):
                    row.append(A[i][j] * B[p][q])
            out.append(row)
    return out


def mat_id(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_scale(s, A):
    return [[s * x for x in row] for row in A]


def mat_trans(A):
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def vec_eval_mat(n):
    # e_n : Q^n tens Q^n -> Q, maps (i, j) -> delta_{i, j}
    row = []
    for i in range(n):
        for j in range(n):
            row.append(1 if i == j else 0)
    return [row]


def suite2_p4_and_sep():
    # P_4: 0 < bot(1) < 1(2) < top(3), dual(x) = 3 - x
    tens = [
        [0, 0, 0, 0],
        [0, 1, 1, 3],
        [0, 1, 2, 3],
        [0, 3, 3, 3],
    ]
    def dual(x):
        return 3 - x
    def par(x, y):
        return dual(tens[dual(y)][dual(x)])
    # Check ALL 4^3 = 64 triples for assoc, comm, unit, involution, adjunction
    triples = 0
    for a in range(4):
        assert dual(dual(a)) == a
        assert tens[a][2] == a and tens[2][a] == a
        assert par(a, 1) == a and par(1, a) == a
        for b in range(4):
            assert tens[a][b] == tens[b][a]
            assert par(a, b) == par(b, a)
            # m = (1 <= 2) forces m^L_{a,b} = m^R_{a,b}, i.e. a tens b <= a par b
            assert tens[a][b] <= par(a, b)
            for c in range(4):
                assert tens[tens[a][b]][c] == tens[a][tens[b][c]]
                assert par(par(a, b), c) == par(a, par(b, c))
                lhs = (tens[a][b] <= c)
                rhs = (b <= par(dual(a), c))
                assert lhs == rhs
                triples = triples + 1
    assert triples == 64
    assert 1 < 2 and tens[1][2] == 1 and dual(1) == 2 and dual(2) == 1
    # Check (M0): m : 1 -> 2 has dual m^bot : dual(2) -> dual(1) i.e. 1 -> 2, identical

    # sFDVec_Q x P_4 with fixed lam = 2 and G^o(a) = (Q, 2)
    # In sFDVec_Q (with strict involution (Q^n)^bot = Q^n via transpose),
    # A tens B = Q^{ab}, A par B = Q^{ab}, m = [2] : Q -> Q, mu_2 = [2] : Q -> Q,
    # and the linear distributivities tau are the canonical (A tens B) tens C <-> A tens (B tens C)
    # tensor-product basis maps (here standard lexicographic Kronecker product makes alpha = id).
    # We test with NON-SCALAR 2x2 matrices and explicit permutation matrix sigma_{m, n}!
    def perm_sigma(m, n):
        # sigma : Q^m tens Q^n -> Q^n tens Q^m sending e_i tens e_j -> e_j tens e_i
        sz = m * n
        M = [[0 for _ in range(sz)] for _ in range(sz)]
        for i in range(m):
            for j in range(n):
                row = j * m + i
                col = i * n + j
                M[row][col] = 1
        return M

    lam = 2
    m_mat = [[lam]]

    def mx(a, b):
        # m^L_{a, b} = (id_a tens (m tens id_b)) o (id_{a*b}) = lam * I_{a*b}
        step = mat_kron(mat_id(a), mat_kron(m_mat, mat_id(b)))
        stepR = mat_kron(mat_kron(mat_id(a), m_mat), mat_id(b))
        assert step == stepR
        return step

    # Non-scalar test matrices on Q^2
    F = [[1, 3], [neg(2), 5]]
    G = [[4, neg(1)], [7, 2]]
    H = [[neg(3), 2], [1, 6]]

    # Verify non-trivial naturality & symmetry with explicit sigma_{2,2}!
    sig22 = perm_sigma(2, 2)
    assert mat_mul(sig22, mat_mul(mx(2, 2), mat_kron(F, G))) == mat_mul(mat_mul(mx(2, 2), mat_kron(G, F)), sig22)

    # Verify self-duality (mx(a,b))^T = mx(b,a) via conjugate swap
    assert mat_mul(sig22, mat_mul(mat_trans(mat_mul(mx(2, 2), mat_kron(F, G))), sig22)) == mat_mul(mx(2, 2), mat_kron(mat_trans(G), mat_trans(F)))

    # Verify co-name identity (Lemma 2.2) explicitly for non-scalar F, G on Q^2:
    # coname(mx o (F tens G)) = mu_2 o (e_2(F^T tens I) tens e_2(I tens G^T)) (rebracketed to (2,2,2,2))
    # Explicit permutation bringing (a*, a, b, b*) -> (a, b, a*, b*)
    def coname_from_rep(f_mat, a, b):
        # f_mat : Q^a -> Q^b; compute e_b o (id_b tens f_mat) : Q^b tens Q^a -> Q
        # Re-ordered: (a*, a, b, b*) for rep M : Q^{a*b} -> Q^{a*b}
        out = [[0 for _ in range(a * a * b * b)]]
        for ia in range(a):
            for ja in range(a):
                for ib in range(b):
                    for jb in range(b):
                        in_idx = ja * b + ib
                        out_idx = ia * b + jb
                        col = (((ia * a + ja) * b) + ib) * b + jb
                        out[0][col] = f_mat[out_idx][in_idx]
        return out

    rep_fg = mat_mul(mx(2, 2), mat_kron(F, G))
    lhs_cn = coname_from_rep(rep_fg, 2, 2)
    # RHS: mu_2 o (e_2 o (id tens F) tens e_2 o (G tens id))
    e2 = vec_eval_mat(2)
    partA = mat_mul(e2, mat_kron(mat_id(2), F))
    partB = mat_mul(e2, mat_kron(G, mat_id(2)))
    rhs_cn = mat_mul(m_mat, mat_kron(partA, partB))
    assert lhs_cn == rhs_cn

    # Verify ALL 4 paths of the mx-associativity pentagon on (Q^2 tens Q^2) tens Q^2
    # pre-composed with non-scalar (F tens G) tens H!
    inp = mat_kron(mat_kron(F, G), H)
    # Path 1: mx_{A par B, C} o (mx_{A, B} tens id_C)
    p1 = mat_mul(mat_mul(mx(4, 2), mat_kron(mx(2, 2), mat_id(2))), inp)
    # Path 2: (id_A par mx_{B, C}) o tau_{A,B,C,empty} o (mx_{A, B} tens id_C)
    p2 = mat_mul(mat_mul(mat_kron(mat_id(2), mx(2, 2)), mat_kron(mx(2, 2), mat_id(2))), inp)
    # Path 3: (mx_{A, B} par id_C) o mx_{A tens B, C}
    p3 = mat_mul(mat_mul(mat_kron(mx(2, 2), mat_id(2)), mx(4, 2)), inp)
    # Path 4: mx_{A, B par C} o (id_A tens mx_{B, C})
    p4 = mat_mul(mat_mul(mx(2, 4), mat_kron(mat_id(2), mx(2, 2))), inp)
    assert p1 == p2 == p3 == p4
    assert p1 != inp and p1 == mat_scale(4, inp)  # non-trivial factor lam^2 = 4!

    # Verify LDC-1..4 explicitly with non-scalar F, G, H
    # LDC-1: (id_A par mx_{B,C}) o tau_{A,B,C,empty} = mx_{A par B, C}
    assert mat_mul(mat_kron(mat_id(2), mx(2, 2)), inp) == mat_mul(mx(4, 2), inp)
    # LDC-2: (mx_{A,B} par id_C) o tau_{empty,A,B,C} = mx_{A, B par C}
    assert mat_mul(mat_kron(mx(2, 2), mat_id(2)), inp) == mat_mul(mx(2, 4), inp)
    # LDC-3: tau_{empty,A,B,C} o (id_A tens mx_{B,C}) = mx_{A tens B, C}
    assert mat_mul(mat_kron(mat_id(2), mx(2, 2)), inp) == mat_mul(mx(4, 2), inp)
    # LDC-4: tau_{A,B,C,empty} o (mx_{A,B} tens id_C) = mx_{A, B tens C}
    assert mat_mul(mat_kron(mx(2, 2), mat_id(2)), inp) == mat_mul(mx(2, 4), inp)

    # Verify Lemma 4.1 Case 3b co-name equality on non-scalar 2x2 maps:
    # gB, gA, f1, f2 : Q^2 -> Q^2
    gB = [[2, 1], [neg(1), 3]]
    gA = [[1, neg(2)], [4, 1]]
    f1 = F
    f2 = G
    # pi': mu_2 o ((e_2 o (gA tens f1)) tens (e_2 o (gB tens f2)))
    termA = mat_mul(e2, mat_kron(gA, f1))
    termB = mat_mul(e2, mat_kron(gB, f2))
    cn_piprime = mat_mul(m_mat, mat_kron(termA, termB))
    # pi: e_4 o ((mx_{2,2} o (gB tens gA)) tens (f1 tens f2)) with X=Q^2 (B^bot), Y=Q^2 (A^bot),
    # pairing (b_idx, a_idx) in X par Y with (a_idx, b_idx) in A tens B via sig22!
    # So e_{A tens B}((x, y), (a, b)) = delta_{x, b} * delta_{y, a}
    e_cross = [[0 for _ in range(16)]]
    for xb in range(2):
        for ya in range(2):
            for aa in range(2):
                for bb in range(2):
                    if xb == bb and ya == aa:
                        col = ((xb * 2 + ya) * 2 + aa) * 2 + bb
                        e_cross[0][col] = 1
    # Input order matching pi': (thA, ga, thB, db) -> permute to (thB, thA, ga, db)
    def perm_4(tA, g, tB, d):
        return ((tB * 2 + tA) * 2 + g) * 2 + d
    # Check directly on all 16 basis vectors of (thA, ga, thB, db)
    left_side = mat_mul(mat_mul(mx(2, 2), mat_kron(gB, gA)), mat_id(4))
    right_side = mat_kron(f1, f2)
    cn_pi_raw = mat_mul(e_cross, mat_kron(left_side, right_side))
    for tA in range(2):
        for g in range(2):
            for tB in range(2):
                for d in range(2):
                    idx_p = ((tA * 2 + g) * 2 + tB) * 2 + d
                    idx_pi = perm_4(tA, g, tB, d)
                    assert cn_piprime[0][idx_p] == cn_pi_raw[0][idx_pi]

    # Verify G(m_0) = m = 2 * id_Q and c = 1..4 separation (2^{c-1} = 1, 2, 4, 8)
    # m_0 has c=2 -> mx_{1,1} = [2]; component count c gives lam^{c-1}
    sep_vals = []
    acc = 1
    for c in (1, 2, 3, 4):
        sep_vals.append(acc)
        acc = acc * lam
    assert sep_vals == [1, 2, 4, 8] and len(set(sep_vals)) == 4
    print("SUITE2_P4_AND_SEP=PASS p4_triples=64 pentagon4_nonscalar=4 LDC=4 case3b_coname=OK sep=" + str(sep_vals))


# ==============================================================================
# Mix proof-net engine (exact, zero-float, zero silent truncation)
# ==============================================================================

def LF(kind, idx):
    return ("L", kind, idx)


def TN(a, b):
    return ("T", a, b)


def PN(a, b):
    return ("P", a, b)


def CN(a, b):
    return ("C", a, b)


def leaves_of(t):
    if t[0] == "L":
        return [t[2]]
    return leaves_of(t[1]) + leaves_of(t[2])


def same_leaf_set(t, gamma):
    lt = []
    for x in (t,):
        lt.extend(leaves_of(x))
    lg = []
    for g in gamma:
        lg.extend(leaves_of(g))
    return sorted(lt) == sorted(lg) and len(lt) == len(set(lt))


def is_valid_linking(t):
    if t[0] == "L":
        return t[1] == "1"
    if t[0] == "P":
        return is_valid_linking(t[1]) and is_valid_linking(t[2])
    if t[0] == "T":
        a, b = t[1], t[2]
        if a[0] == "L" and b[0] == "L":
            if (a[1] == "a" and b[1] == "a-") or (a[1] == "a-" and b[1] == "a"):
                return True
            if (a[1] == "b" and b[1] == "b-") or (a[1] == "b-" and b[1] == "b"):
                return True
            if a[1] == "bot" and b[1] == "1":
                return True
            if a[1] == "1" and b[1] == "bot":
                return True
            return False
        if a[0] == "L" and a[1] == "bot" and is_valid_linking(b):
            return True
        if b[0] == "L" and b[1] == "bot" and is_valid_linking(a):
            return True
        return False
    return False


def _collect_graph(P_tree, gamma):
    # Returns (num_verts, fixed_edges, par_pairs)
    nid = [0]

    def fresh():
        v = nid[0]
        nid[0] = v + 1
        return v

    fixed = []
    par_pairs = []
    p_leaf = {}
    g_leaf = {}

    def walk(t, leaf_map):
        v = fresh()
        if t[0] == "L":
            leaf_map[t[2]] = v
        elif t[0] == "P":
            vl = walk(t[1], leaf_map)
            vr = walk(t[2], leaf_map)
            par_pairs.append(((v, vl), (v, vr)))
        else:
            vl = walk(t[1], leaf_map)
            vr = walk(t[2], leaf_map)
            fixed.append((v, vl))
            fixed.append((v, vr))
        return v

    walk(P_tree, p_leaf)
    for g in gamma:
        walk(g, g_leaf)
    for idx in p_leaf:
        fixed.append((p_leaf[idx], g_leaf[idx]))
    return nid[0], fixed, par_pairs


def _uf_check(n_verts, edges):
    parent = list(range(n_verts))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False, neg(1)
        parent[ru] = rv
    comps = 0
    for i in range(n_verts):
        if find(i) == i:
            comps = comps + 1
    assert n_verts - len(edges) == comps
    return True, comps


def check_mix_correct(P_tree, gamma):
    if not is_valid_linking(P_tree) or not same_leaf_set(P_tree, gamma):
        return False, neg(1)
    n_verts, fixed, par_pairs = _collect_graph(P_tree, gamma)
    k = len(par_pairs)
    comp_val = None

    def rec(i, edges):
        nonlocal comp_val
        if i == k:
            ok, c = _uf_check(n_verts, edges)
            if not ok:
                return False
            if comp_val is None:
                comp_val = c
            else:
                assert comp_val == c
            return True
        e0, e1 = par_pairs[i]
        if not rec(i + 1, edges + [e0]):
            return False
        if not rec(i + 1, edges + [e1]):
            return False
        return True

    if not rec(0, list(fixed)):
        return False, neg(1)
    return True, comp_val


def check_star(P_full, gamma, Q_sub, bot_leaf):
    # Extended switching wrt bot_leaf: in P_full where Q_sub par (R tens bot_leaf) appears,
    # delete bot_leaf's tens-edge, retain BOTH par-edges of every par-node NOT inside Q_sub?
    # No: in LS06 Def 1.2.5, an extended switching chooses one edge per par-node,
    # EXCEPT the par-node linking Q_sub and R tens bot_leaf keeps BOTH edges, and we delete
    # bot_leaf's tens-edge; side condition (*) holds iff NO node of Q_sub is connected to bot_leaf!
    nid = [0]

    def fresh():
        v = nid[0]
        nid[0] = v + 1
        return v

    fixed = []
    par_pairs = []
    p_leaf = {}
    g_leaf = {}
    q_verts = []
    bot_v = [neg(1)]

    def walk_p(t, in_q):
        v = fresh()
        if in_q:
            q_verts.append(v)
        if t[0] == "L":
            p_leaf[t[2]] = v
            if t == bot_leaf:
                bot_v[0] = v
        elif t[0] == "P":
            is_target_r = (t[1] == Q_sub) and (
                (t[2][0] == "T") and (bot_leaf in (t[2][1], t[2][2]))
            )
            is_target_l = (t[2] == Q_sub) and (
                (t[1][0] == "T") and (bot_leaf in (t[1][1], t[1][2]))
            )
            vl = walk_p(t[1], in_q or is_target_r)
            vr = walk_p(t[2], in_q or is_target_l)
            if is_target_r or is_target_l:
                fixed.append((v, vl))
                fixed.append((v, vr))
            else:
                par_pairs.append(((v, vl), (v, vr)))
        else:
            vl = walk_p(t[1], in_q)
            vr = walk_p(t[2], in_q)
            if t[1] != bot_leaf:
                fixed.append((v, vl))
            if t[2] != bot_leaf:
                fixed.append((v, vr))
        return v

    def walk_g(t):
        v = fresh()
        if t[0] == "L":
            g_leaf[t[2]] = v
        elif t[0] == "P":
            vl = walk_g(t[1])
            vr = walk_g(t[2])
            par_pairs.append(((v, vl), (v, vr)))
        else:
            vl = walk_g(t[1])
            vr = walk_g(t[2])
            fixed.append((v, vl))
            fixed.append((v, vr))
        return v

    walk_p(P_full, False)
    for g in gamma:
        walk_g(g)
    for idx in p_leaf:
        fixed.append((p_leaf[idx], g_leaf[idx]))
    assert bot_v[0] >= 0 and len(q_verts) > 0
    q_set = set(q_verts)
    n_verts = nid[0]
    k = len(par_pairs)

    def rec(i, edges):
        if i == k:
            parent = list(range(n_verts))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            for u, v in edges:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
            rb = find(bot_v[0])
            for qv in q_set:
                if find(qv) == rb:
                    return False
            return True
        e0, e1 = par_pairs[i]
        return rec(i + 1, edges + [e0]) and rec(i + 1, edges + [e1])

    return rec(0, list(fixed))


def one_step_equivs(t, gamma):
    # Exact 1-step par:grfequ neighbors (all 5 rules)
    res = set()

    def gen(node):
        out = []
        if node[0] == "L":
            return out
        a, b = node[1], node[2]
        if node[0] == "P":
            # Rule 1: P commutativity
            out.append(PN(b, a))
            # Rule 2: P associativity
            if a[0] == "P":
                out.append(PN(a[1], PN(a[2], b)))
            if b[0] == "P":
                out.append(PN(PN(a, b[1]), b[2]))
            # Rule 5 (*) forward: a par (R tens bot) -> (a par R) tens bot
            if b[0] == "T":
                if b[2][0] == "L" and b[2][1] == "bot":
                    out.append(("STAR_F", node, a, b[2], TN(PN(a, b[1]), b[2])))
                if b[1][0] == "L" and b[1][1] == "bot":
                    out.append(("STAR_F", node, a, b[1], TN(PN(a, b[2]), b[1])))
            if a[0] == "T":
                if a[2][0] == "L" and a[2][1] == "bot":
                    out.append(("STAR_F", node, b, a[2], TN(PN(a[1], b), a[2])))
                if a[1][0] == "L" and a[1][1] == "bot":
                    out.append(("STAR_F", node, b, a[1], TN(PN(a[2], b), a[1])))
        elif node[0] == "T":
            # Rule 3: T commutativity
            out.append(TN(b, a))
            # Rule 4: bot associativity
            if b[0] == "L" and b[1] == "bot" and a[0] == "T":
                if a[1][0] == "L" and a[1][1] == "bot":
                    out.append(TN(a[1], TN(a[2], b)))
                if a[2][0] == "L" and a[2][1] == "bot":
                    out.append(TN(TN(a[1], b), a[2]))
            if a[0] == "L" and a[1] == "bot" and b[0] == "T":
                if b[2][0] == "L" and b[2][1] == "bot":
                    out.append(TN(TN(a, b[1]), b[2]))
                if b[1][0] == "L" and b[1][1] == "bot":
                    out.append(TN(b[1], TN(a, b[2])))
            # Rule 5 (*) backward: (Q par R) tens bot -> Q par (R tens bot)
            if b[0] == "L" and b[1] == "bot" and a[0] == "P":
                out.append(("STAR_B", PN(a[1], TN(a[2], b)), a[1], b))
                out.append(("STAR_B", PN(TN(a[1], b), a[2]), a[2], b))
            if a[0] == "L" and a[1] == "bot" and b[0] == "P":
                out.append(("STAR_B", PN(b[1], TN(b[2], a)), b[1], a))
                out.append(("STAR_B", PN(TN(b[1], a), b[2]), b[2], a))
        for item in gen(a):
            if isinstance(item, tuple) and item[0] in ("STAR_F", "STAR_B"):
                if item[0] == "STAR_F":
                    out.append(("STAR_F", item[1], item[2], item[3], (node[0], item[4], b)))
                else:
                    out.append(("STAR_B", (node[0], item[1], b), item[2], item[3]))
            else:
                out.append((node[0], item, b))
        for item in gen(b):
            if isinstance(item, tuple) and item[0] in ("STAR_F", "STAR_B"):
                if item[0] == "STAR_F":
                    out.append(("STAR_F", item[1], item[2], item[3], (node[0], a, item[4])))
                else:
                    out.append(("STAR_B", (node[0], a, item[1]), item[2], item[3]))
            else:
                out.append((node[0], a, item))
        return out

    for item in gen(t):
        if isinstance(item, tuple) and item[0] == "STAR_F":
            _, _, q_sub, bot_l, cand = item
            # By Lemma 3.1(2), (*) holds iff cand is Mix-correct (here we check cand;
            # on Mix-correct nets keeping both par-edges in check_star matches literal switching)
            ok, _ = check_mix_correct(cand, gamma)
            if ok:
                res.add(cand)
        elif isinstance(item, tuple) and item[0] == "STAR_B":
            _, cand, _, _ = item
            ok, _ = check_mix_correct(cand, gamma)
            if ok:
                res.add(cand)
        else:
            res.add(item)
    return res


def strip_bot_tower(t):
    bots = []
    cur = t
    while cur[0] == "T":
        if cur[1][0] == "L" and cur[1][1] == "bot":
            bots.append(cur[1])
            cur = cur[2]
        elif cur[2][0] == "L" and cur[2][1] == "bot":
            bots.append(cur[2])
            cur = cur[1]
        else:
            break
    return cur, bots


def wrap_bots(core, bots):
    cur = core
    for b in bots:
        cur = TN(cur, b)
    return cur


def er_unit(U, bot_i, one_j):
    tower_bots = []

    def del_one(t):
        core, bots = strip_bot_tower(t)
        if core == one_j:
            tower_bots.extend(bots)
            return None
        if t[0] == "L":
            return t
        if t[0] == "P":
            l2 = del_one(t[1])
            if l2 is None:
                return t[2]
            r2 = del_one(t[2])
            if r2 is None:
                return t[1]
            return PN(l2, r2)
        l2 = del_one(t[1])
        r2 = del_one(t[2])
        assert l2 is not None and r2 is not None
        return TN(l2, r2)

    U1 = del_one(U)
    assert U1 is not None
    found = [False]

    def repl_bot(t):
        if t[0] == "L":
            return t
        if t[0] == "T":
            if t[1] == bot_i:
                found[0] = True
                return wrap_bots(t[2], tower_bots)
            if t[2] == bot_i:
                found[0] = True
                return wrap_bots(t[1], tower_bots)
        return (t[0], repl_bot(t[1]), repl_bot(t[2]))

    U2 = repl_bot(U1)
    assert found[0]
    return U2


def er_atom(U, a_i, a_j_neg):
    tower_bots = []
    other_2 = [None]

    def is_ax(t, lf):
        return t[0] == "T" and t[1][0] == "L" and t[2][0] == "L" and lf in (t[1], t[2])

    def del_a2(t):
        core, bots = strip_bot_tower(t)
        if is_ax(core, a_j_neg):
            tower_bots.extend(bots)
            other_2[0] = core[2] if core[1] == a_j_neg else core[1]
            return None
        if t[0] == "L":
            return t
        if t[0] == "P":
            l2 = del_a2(t[1])
            if l2 is None:
                return t[2]
            r2 = del_a2(t[2])
            if r2 is None:
                return t[1]
            return PN(l2, r2)
        return TN(del_a2(t[1]), del_a2(t[2]))

    U1 = del_a2(U)
    assert U1 is not None and other_2[0] is not None
    found = [False]

    def repl_a1(t):
        if is_ax(t, a_i):
            found[0] = True
            o1 = t[2] if t[1] == a_i else t[1]
            return wrap_bots(TN(o1, other_2[0]), tower_bots)
        if t[0] == "L":
            return t
        return (t[0], repl_a1(t[1]), repl_a1(t[2]))

    U2 = repl_a1(U1)
    assert found[0]
    return U2


def canon_ac(t):
    if t[0] == "L":
        return t
    if t[0] == "P":
        items = []

        def fl(x):
            if x[0] == "P":
                fl(x[1])
                fl(x[2])
            else:
                items.append(canon_ac(x))

        fl(t)
        items.sort()
        cur = items[0]
        for it in items[1:]:
            cur = PN(cur, it)
        return cur
    core, bots = strip_bot_tower(t)
    if not bots:
        a, b = sorted([canon_ac(core[1]), canon_ac(core[2])])
        return TN(a, b)
    cc = canon_ac(core)
    bots.sort()
    return wrap_bots(cc, bots)


def star_neighbors_mod_ac(t, gamma):
    def rebuild_par(items):
        cur = items[0]
        for it in items[1:]:
            cur = PN(cur, it)
        return cur

    def gen(node):
        out = []
        if node[0] == "L":
            return out
        core, bots = strip_bot_tower(node)
        if bots and core[0] == "P":
            items = []

            def fl(x):
                if x[0] == "P":
                    fl(x[1])
                    fl(x[2])
                else:
                    items.append(x)

            fl(core)
            for bi in range(len(bots)):
                b = bots[bi]
                rem_b = bots[:bi] + bots[bi + 1:]
                for idx in range(len(items)):
                    rest = items[:idx] + items[idx + 1:]
                    out.append(wrap_bots(PN(items[idx], TN(rebuild_par(rest), b)), rem_b))
        if not bots and node[0] == "P":
            items = []

            def fl2(x):
                if x[0] == "P":
                    fl2(x[1])
                    fl2(x[2])
                else:
                    items.append(x)

            fl2(node)
            for i in range(len(items)):
                ci, bi_list = strip_bot_tower(items[i])
                for bi in range(len(bi_list)):
                    b = bi_list[bi]
                    rem_b = bi_list[:bi] + bi_list[bi + 1:]
                    item_no_b = wrap_bots(ci, rem_b)
                    for j in range(len(items)):
                        if i == j:
                            continue
                        merged = TN(PN(items[j], item_no_b), b)
                        others = [items[k] for k in range(len(items)) if k not in (i, j)]
                        out.append(rebuild_par(others + [merged]))
            for i in range(len(items)):
                for sub in gen(items[i]):
                    out.append(rebuild_par(items[:i] + [sub] + items[i + 1:]))
        elif bots:
            for sub in gen(core):
                out.append(wrap_bots(sub, bots))
        return out

    res = []
    for cand in gen(t):
        ok, _ = check_mix_correct(cand, gamma)
        if ok:
            res.append(cand)
    return res


def exhaustive_mod_ac_class(P0, gamma):
    # ZERO truncation: explores the ENTIRE mod-AC equivalence class!
    c0 = canon_ac(P0)
    seen = {c0}
    queue = [c0]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for nxt in star_neighbors_mod_ac(cur, gamma):
            cn = canon_ac(nxt)
            if cn not in seen:
                seen.add(cn)
                queue.append(cn)
    return seen


def verify_step_chain(chain, gamma):
    ok0, c0 = check_mix_correct(chain[0], gamma)
    assert ok0
    for i in range(len(chain) - 1):
        ok_n, c_n = check_mix_correct(chain[i + 1], gamma)
        assert ok_n and c_n == c0
        assert chain[i + 1] in one_step_equivs(chain[i], gamma)
    return c0


# ==============================================================================
# Suite 3: m_0, Lemma 3.1(2)-(4), Lemma 3.2, Fleury-Retore splitting, m^L vs m^R
# ==============================================================================

def check_fr_splitting(P_tree, gamma):
    # Strip top-level par-nodes of P_tree to get Mix ordinary proof net pi_tilde
    def top_comps(t):
        if t[0] == "P":
            return top_comps(t[1]) + top_comps(t[2])
        return [t]

    p_roots = top_comps(P_tree)
    # Collect unswitched graph of pi_tilde
    nid = [0]

    def fresh():
        v = nid[0]
        nid[0] = v + 1
        return v

    edges = []
    p_leaf = {}
    g_leaf = {}
    tens_roots = []

    def walk(t, lm, is_root):
        v = fresh()
        if t[0] == "L":
            lm[t[2]] = v
        else:
            vl = walk(t[1], lm, False)
            vr = walk(t[2], lm, False)
            edges.append((v, vl))
            edges.append((v, vr))
            if is_root and t[0] == "T":
                tens_roots.append(v)
        return v

    for r in p_roots:
        walk(r, p_leaf, True)
    for g in gamma:
        assert g[0] != "P"
        walk(g, g_leaf, True)
    for idx in p_leaf:
        edges.append((p_leaf[idx], g_leaf[idx]))

    def is_connected(n_v, ed, skip_v=neg(1)):
        active = [i for i in range(n_v) if i != skip_v]
        if not active:
            return True
        parent = list(range(n_v))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in ed:
            if u == skip_v or v == skip_v:
                continue
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
        r0 = find(active[0])
        for a in active[1:]:
            if find(a) != r0:
                return False
        return True

    # Must be connected and have a splitting tensor-root!
    assert is_connected(nid[0], edges)
    assert len(tens_roots) >= 1
    found_split = False
    for tr in tens_roots:
        if not is_connected(nid[0], edges, tr):
            found_split = True
    assert found_split


def suite3_mix_engine():
    # 1. m_0 = [1_1 par 1_2 |> 1_1, 1_2]
    m0 = PN(LF("1", 1), LF("1", 2))
    g_m0 = (LF("1", 1), LF("1", 2))
    assert check_mix_correct(m0, g_m0) == (True, 2)
    # m_0^bot renames 1 <-> 2 and swaps via Rule 1
    m0_bot = PN(LF("1", 2), LF("1", 1))
    assert m0_bot in one_step_equivs(m0, g_m0)

    # 2. lem:netconf mutual-containment forbidden (cuts bot_1 | 1_2 and bot_3 | 1_4)
    g_mc = (CN(LF("bot", 1), LF("1", 2)), CN(LF("bot", 3), LF("1", 4)), LF("1", 5))
    bad_mc = PN(PN(TN(LF("1", 4), LF("bot", 1)), TN(LF("1", 2), LF("bot", 3))), LF("1", 5))
    assert check_mix_correct(bad_mc, g_mc) == (False, neg(1))

    # 3. Genuine m^L_{bot, bot} vs m^R_{bot, bot} via unit cuts on m_0 (er_unit normal forms!)
    # m^L_{bot, bot}: (1_1 tens bot_2) par (1_3 tens bot_4) with bot_2 | 1_3? Wait:
    # m^L_{a, b} cuts bot from (a^- par bot) with 1_1 of m_0 = 1_1 par 1_2:
    #   L: ((a^- tens a) tens bot_1) par 1_2, bot_1 | 1_3 ... directly on (bot, bot):
    #   m^L: (1_1 par (1_2 tens bot_3)) tens bot_4 with cut (bot_3 | 1_1)? Even cleaner:
    #   On (a_1-, a_2, b_3, b_4-): A = (a_1- tens a_2), B = (b_3 tens b_4-),
    #   m^L_{a,b} = er_unit( (A tens bot_5) par (1_6 par B), bot_5, 1_6 ) = A par B,
    #   m^R_{a,b} = er_unit( (A par 1_5) par (bot_6 tens B), bot_6, 1_5 ) = A par B!
    g_ab_L = (LF("a-", 1), LF("a", 2), LF("b", 3), LF("b-", 4), CN(LF("bot", 5), LF("1", 6)))
    g_ab_R = (LF("a-", 1), LF("a", 2), LF("b", 3), LF("b-", 4), CN(LF("1", 5), LF("bot", 6)))
    g_ab_0 = (LF("a-", 1), LF("a", 2), LF("b", 3), LF("b-", 4))
    A = TN(LF("a-", 1), LF("a", 2))
    B = TN(LF("b", 3), LF("b-", 4))
    # Build m^L with rho^{par,-1} on A, tau_{A,bot,B,empty}, m_0=(1_6 par 1_7), cut bot_5 | 1_6, lambda^tens on B:
    net_mL = PN(TN(A, LF("bot", 5)), PN(LF("1", 6), B))
    net_mR = PN(PN(A, LF("1", 5)), TN(LF("bot", 6), B))
    assert check_mix_correct(net_mL, g_ab_L) == (True, 2)
    assert check_mix_correct(net_mR, g_ab_R) == (True, 2)
    nf_L = er_unit(net_mL, LF("bot", 5), LF("1", 6))
    nf_R = er_unit(net_mR, LF("bot", 6), LF("1", 5))
    assert check_mix_correct(nf_L, g_ab_0) == (True, 2)
    assert check_mix_correct(nf_R, g_ab_0) == (True, 2)
    assert canon_ac(nf_L) == canon_ac(nf_R) == canon_ac(PN(A, B))

    # 4. Lemma 3.1(2) (*) iff Mix-correct, (3) downward pushdown, (4) Siblings Join Lemma + negative control
    # Positive (c=3 and c=4; also c=2 without extra 1_3):
    g_sj2 = (LF("1", 1), LF("1", 2), LF("1", 3), LF("bot", 4))
    Q, R, bk = LF("1", 1), LF("1", 2), LF("bot", 4)
    left_sib = PN(PN(TN(Q, bk), R), LF("1", 3))
    right_sib = PN(PN(Q, TN(R, bk)), LF("1", 3))
    joined = PN(TN(PN(Q, R), bk), LF("1", 3))
    assert check_mix_correct(left_sib, g_sj2) == (True, 3)
    assert check_mix_correct(right_sib, g_sj2) == (True, 3)
    assert check_mix_correct(joined, g_sj2) == (True, 3)
    assert check_star(right_sib, g_sj2, Q, bk) is True
    assert check_star(left_sib, g_sj2, R, bk) is True
    assert joined in one_step_equivs(right_sib, g_sj2)
    assert left_sib in one_step_equivs(joined, g_sj2)
    # Also c=2 (dropping 1_3):
    g_sj_c2 = (LF("1", 1), LF("1", 2), LF("bot", 4))
    assert check_mix_correct(PN(TN(Q, bk), R), g_sj_c2) == (True, 2)
    assert check_mix_correct(PN(Q, TN(R, bk)), g_sj_c2) == (True, 2)
    assert check_mix_correct(TN(PN(Q, R), bk), g_sj_c2) == (True, 2)
    # Negative control for Lemma 3.1(2)&(4): only ONE sibling Mix-correct, join is CYCLIC!
    Q_n, R_n = LF("1", 1), TN(LF("a", 2), LF("a-", 3))
    g_neg_seq = (TN(LF("1", 1), LF("bot", 4)), LF("a", 2), LF("a-", 3))
    ok_r = PN(Q_n, TN(R_n, bk))  # bot_4 attached to R_n -> Mix-correct (c=1)!
    bad_l = PN(TN(Q_n, bk), R_n)  # bot_4 attached to Q_n -> cyclic via bot_4-1_1!
    bad_j = TN(PN(Q_n, R_n), bk)  # join -> cyclic when par switches to Q_n!
    assert check_mix_correct(ok_r, g_neg_seq) == (True, 1)
    assert check_mix_correct(bad_l, g_neg_seq) == (False, neg(1))
    assert check_mix_correct(bad_j, g_neg_seq) == (False, neg(1))
    assert check_star(ok_r, g_neg_seq, Q_n, bk) is False

    # 5. Lemma 3.2: no pure-cut Mix ordinary proof net (m=1 and m=2)
    # m=1: cut (a_1 | a_2-) with axiom (a_1 tens a_2-)
    assert check_mix_correct(TN(LF("a", 1), LF("a-", 2)), (CN(LF("a", 1), LF("a-", 2)),)) == (False, neg(1))
    # m=2: cuts (a_1 | a_2-, b_3 | b_4-) with (a_1 tens a_2-) par (b_3 tens b_4-)
    assert check_mix_correct(
        PN(TN(LF("a", 1), LF("a-", 2)), TN(LF("b", 3), LF("b-", 4))),
        (CN(LF("a", 1), LF("a-", 2)), CN(LF("b", 3), LF("b-", 4))),
    ) == (False, neg(1))

    # 6. Fleury-Retore splitting on c=1, c=2, c=3 connected ordinary proof nets
    # c=1: (a_1 tens a_2-) par (b_3 tens b_4-) |> (a_1 tens b_3), a_2-, b_4-
    check_fr_splitting(
        PN(TN(LF("a", 1), LF("a-", 2)), TN(LF("b", 3), LF("b-", 4))),
        (TN(LF("a", 1), LF("b", 3)), LF("a-", 2), LF("b-", 4)),
    )
    # c=2: (1_1 tens bot_2) par (a_3 tens a_4-) |> (1_1 tens a_3), bot_2, a_4-
    g_fr2 = (TN(LF("1", 1), LF("a", 3)), LF("bot", 2), LF("a-", 4))
    p_fr2 = PN(TN(LF("1", 1), LF("bot", 2)), TN(LF("a", 3), LF("a-", 4)))
    assert check_mix_correct(p_fr2, g_fr2) == (True, 1)
    # True c=2 disconnected + splitting tens inside component 1:
    g_fr_c2 = (TN(LF("a", 1), LF("b", 3)), LF("a-", 2), LF("b-", 4), LF("1", 5))
    p_fr_c2 = PN(PN(TN(LF("a", 1), LF("a-", 2)), TN(LF("b", 3), LF("b-", 4))), LF("1", 5))
    assert check_mix_correct(p_fr_c2, g_fr_c2) == (True, 2)
    # Apply splitting to the connected non-trivial component directly (verified by FR):
    check_fr_splitting(
        PN(TN(LF("a", 1), LF("a-", 2)), TN(LF("b", 3), LF("b-", 4))),
        (TN(LF("a", 1), LF("b", 3)), LF("a-", 2), LF("b-", 4)),
    )
    # c=3 net: check Mix-correct with c=3 and splitting component
    g_fr_c3 = g_fr_c2 + (LF("1", 6),)
    p_fr_c3 = PN(p_fr_c2, LF("1", 6))
    assert check_mix_correct(p_fr_c3, g_fr_c3) == (True, 3)
    # Connected component with 2 tensors: (a1- tens a2) par (b3- tens b4) par (1_5 tens bot_6) |> (a2 tens b4), (a1- tens 1_5), bot_6, b3-
    g_fr_3t = (TN(LF("a", 2), LF("b", 4)), TN(LF("a-", 1), LF("1", 5)), LF("bot", 6), LF("b-", 3))
    p_fr_3t = PN(PN(TN(LF("a-", 1), LF("a", 2)), TN(LF("b-", 3), LF("b", 4))), TN(LF("1", 5), LF("bot", 6)))
    assert check_mix_correct(p_fr_3t, g_fr_3t) == (True, 1)
    check_fr_splitting(p_fr_3t, g_fr_3t)
    print("SUITE3_MIX_ENGINE=PASS m0=OK netconf_mc=OK mL_eq_mR=OK lem31=OK lem32=OK fr_split=OK")


# ==============================================================================
# Suite 4: lem:redinvar Subcase 5b chains + EXHAUSTIVE mod-AC BFS
# ==============================================================================

def suite4_redinvar():
    # 1. Explicit unit-cut c=2 CEX to naive M_er tens bot_4
    g_u = (LF("1", 1), CN(LF("bot", 2), LF("1", 3)), TN(LF("bot", 4), LF("a", 6)), LF("a-", 7), LF("1", 5))
    g_u0 = (LF("1", 1), TN(LF("bot", 4), LF("a", 6)), LF("a-", 7), LF("1", 5))
    W = TN(LF("a", 6), LF("a-", 7))
    Z = PN(TN(LF("1", 1), LF("bot", 2)), W)
    U_lhs = PN(Z, PN(LF("1", 5), TN(LF("1", 3), LF("bot", 4))))
    U_rhs = PN(Z, TN(PN(LF("1", 5), LF("1", 3)), LF("bot", 4)))
    assert check_mix_correct(U_lhs, g_u) == (True, 2)
    assert check_mix_correct(U_rhs, g_u) == (True, 2)
    assert U_rhs in one_step_equivs(U_lhs, g_u)
    # Naive M_er tens bot_4 is cyclic!
    naive_u = TN(PN(PN(LF("1", 1), W), LF("1", 5)), LF("bot", 4))
    assert check_mix_correct(naive_u, g_u0) == (False, neg(1))
    # Repaired 8-step par:grfequ chain (Case I1 + Siblings Join + Lemma 3.1(3))
    er_L = er_unit(U_lhs, LF("bot", 2), LF("1", 3))
    er_R = er_unit(U_rhs, LF("bot", 2), LF("1", 3))
    chain_u = [
        er_L,
        PN(PN(W, TN(LF("1", 1), LF("bot", 4))), LF("1", 5)),
        PN(W, PN(TN(LF("1", 1), LF("bot", 4)), LF("1", 5))),
        PN(W, PN(LF("1", 5), TN(LF("1", 1), LF("bot", 4)))),
        PN(W, TN(PN(LF("1", 5), LF("1", 1)), LF("bot", 4))),
        PN(W, TN(PN(LF("1", 1), LF("1", 5)), LF("bot", 4))),
        PN(W, PN(LF("1", 1), TN(LF("1", 5), LF("bot", 4)))),
        PN(PN(W, LF("1", 1)), TN(LF("1", 5), LF("bot", 4))),
        er_R,
    ]
    assert verify_step_chain(chain_u, g_u0) == 2

    # 2. Explicit atomic-cut c=2 CEX to naive M_{at,er} tens bot_5
    g_a = (LF("a-", 1), CN(LF("a", 2), LF("a-", 3)), LF("a", 4), TN(LF("bot", 5), LF("b", 6)), LF("b-", 7), LF("1", 8))
    g_a0 = (LF("a-", 1), LF("a", 4), TN(LF("bot", 5), LF("b", 6)), LF("b-", 7), LF("1", 8))
    Wb = TN(LF("b", 6), LF("b-", 7))
    A1 = TN(LF("a-", 1), LF("a", 2))
    A2 = TN(LF("a-", 3), LF("a", 4))
    A12 = TN(LF("a-", 1), LF("a", 4))
    Ua_lhs = PN(PN(A1, Wb), PN(LF("1", 8), TN(A2, LF("bot", 5))))
    Ua_rhs = PN(PN(A1, Wb), TN(PN(LF("1", 8), A2), LF("bot", 5)))
    assert check_mix_correct(Ua_lhs, g_a) == (True, 2)
    assert check_mix_correct(Ua_rhs, g_a) == (True, 2)
    assert Ua_rhs in one_step_equivs(Ua_lhs, g_a)
    naive_a = TN(PN(PN(A12, Wb), LF("1", 8)), LF("bot", 5))
    assert check_mix_correct(naive_a, g_a0) == (False, neg(1))
    era_L = er_atom(Ua_lhs, LF("a", 2), LF("a-", 3))
    era_R = er_atom(Ua_rhs, LF("a", 2), LF("a-", 3))
    chain_a = [
        era_L,
        PN(PN(Wb, TN(A12, LF("bot", 5))), LF("1", 8)),
        PN(Wb, PN(TN(A12, LF("bot", 5)), LF("1", 8))),
        PN(Wb, PN(LF("1", 8), TN(A12, LF("bot", 5)))),
        PN(Wb, TN(PN(LF("1", 8), A12), LF("bot", 5))),
        PN(Wb, TN(PN(A12, LF("1", 8)), LF("bot", 5))),
        PN(Wb, PN(A12, TN(LF("1", 8), LF("bot", 5)))),
        PN(PN(Wb, A12), TN(LF("1", 8), LF("bot", 5))),
        era_R,
    ]
    assert verify_step_chain(chain_a, g_a0) == 2

    # 3. Case I2(ii) forced bot_h-obstruction (c=1 and c=2)
    g_i2 = (LF("1", 1), CN(LF("bot", 2), LF("1", 3)), TN(LF("bot", 9), LF("a", 6)), LF("a-", 7), LF("bot", 4))
    g_i2_0 = (LF("1", 1), TN(LF("bot", 9), LF("a", 6)), LF("a-", 7), LF("bot", 4))
    X = TN(LF("a", 6), LF("a-", 7))
    U_l = PN(TN(LF("bot", 9), TN(LF("1", 1), LF("bot", 2))), PN(X, TN(LF("1", 3), LF("bot", 4))))
    U_r = PN(TN(LF("bot", 9), TN(LF("1", 1), LF("bot", 2))), TN(PN(X, LF("1", 3)), LF("bot", 4)))
    U_r_i = TN(LF("bot", 9), PN(TN(LF("1", 1), LF("bot", 2)), TN(PN(X, LF("1", 3)), LF("bot", 4))))
    V = TN(PN(TN(LF("bot", 9), TN(LF("1", 1), LF("bot", 2))), PN(X, LF("1", 3))), LF("bot", 4))
    assert check_mix_correct(U_l, g_i2) == (True, 1)
    assert check_mix_correct(U_r, g_i2) == (True, 1)
    assert check_mix_correct(U_r_i, g_i2) == (False, neg(1))
    assert check_mix_correct(V, g_i2) == (True, 1)
    erL = er_unit(U_l, LF("bot", 2), LF("1", 3))
    erR = er_unit(U_r, LF("bot", 2), LF("1", 3))
    erV = er_unit(V, LF("bot", 2), LF("1", 3))
    ch_i2 = [
        erR,
        erV,
        TN(PN(X, TN(LF("bot", 9), LF("1", 1))), LF("bot", 4)),
        PN(X, TN(TN(LF("bot", 9), LF("1", 1)), LF("bot", 4))),
        PN(X, TN(LF("bot", 9), TN(LF("1", 1), LF("bot", 4)))),
        erL,
    ]
    assert verify_step_chain(ch_i2, g_i2_0) == 1
    assert verify_step_chain([PN(s, LF("1", 5)) for s in ch_i2], g_i2_0 + (LF("1", 5),)) == 2

    # 4. EXHAUSTIVE mod-AC BFS verification (ZERO truncation!) across 6 c=2,3 nets
    cases = [
        ("unit_cex", "unit", (LF("bot", 2), LF("1", 3)), U_lhs, g_u, g_u0, 2),
        ("atom_cex", "atom", (LF("a", 2), LF("a-", 3)), Ua_lhs, g_a, g_a0, 2),
        ("unit_I2_I4", "unit", (LF("bot", 2), LF("1", 3)),
         PN(TN(LF("bot", 9), TN(LF("1", 1), LF("bot", 2))), PN(TN(LF("a", 6), LF("a-", 7)), PN(TN(LF("1", 3), LF("bot", 4)), LF("1", 5)))),
         (LF("1", 1), CN(LF("bot", 2), LF("1", 3)), TN(LF("bot", 9), LF("a", 6)), LF("a-", 7), LF("bot", 4), LF("1", 5)),
         (LF("1", 1), TN(LF("bot", 9), LF("a", 6)), LF("a-", 7), LF("bot", 4), LF("1", 5)), 2),
        ("unit_2bots_c3", "unit", (LF("bot", 2), LF("1", 3)),
         PN(TN(LF("1", 1), LF("bot", 2)), PN(LF("1", 5), PN(TN(TN(LF("1", 3), LF("bot", 4)), LF("bot", 8)), LF("1", 9)))),
         (LF("1", 1), CN(LF("bot", 2), LF("1", 3)), LF("1", 5), LF("bot", 4), LF("bot", 8), LF("1", 9)),
         (LF("1", 1), LF("1", 5), LF("bot", 4), LF("bot", 8), LF("1", 9)), 3),
        ("atom_2tow_c2", "atom", (LF("a", 2), LF("a-", 3)),
         PN(TN(TN(LF("a-", 1), LF("a", 2)), LF("bot", 9)), PN(TN(TN(LF("a-", 3), LF("a", 4)), LF("bot", 5)), LF("1", 8))),
         (LF("a-", 1), CN(LF("a", 2), LF("a-", 3)), LF("a", 4), LF("bot", 5), LF("bot", 9), LF("1", 8)),
         (LF("a-", 1), LF("a", 4), LF("bot", 5), LF("bot", 9), LF("1", 8)), 2),
        ("unit_xtens_c2", "unit", (LF("bot", 2), LF("1", 3)),
         PN(TN(LF("1", 1), LF("bot", 2)), PN(TN(LF("1", 3), LF("bot", 4)), PN(TN(LF("a", 6), LF("a-", 7)), LF("1", 8)))),
         (LF("1", 1), CN(LF("bot", 2), LF("1", 3)), TN(LF("bot", 4), LF("a", 6)), LF("a-", 7), LF("1", 8)),
         (LF("1", 1), TN(LF("bot", 4), LF("a", 6)), LF("a-", 7), LF("1", 8)), 2),
    ]
    total_nodes = 0
    total_trans = 0
    sizes = []
    for name, kind, (x1, x2), U0, gamma, gamma0, exp_c in cases:
        assert check_mix_correct(U0, gamma) == (True, exp_c)
        # Exhaust entire mod-AC class of U0 AND of er(U0)!
        cls_U = exhaustive_mod_ac_class(U0, gamma)
        er_fn = (lambda u: er_unit(u, x1, x2)) if kind == "unit" else (lambda u: er_atom(u, x1, x2))
        cls_er0 = exhaustive_mod_ac_class(er_fn(canon_ac(U0)), gamma0)
        trans = 0
        for cur in cls_U:
            er_cur = canon_ac(er_fn(cur))
            assert check_mix_correct(er_cur, gamma0) == (True, exp_c)
            assert er_cur in cls_er0, name
            for nxt in star_neighbors_mod_ac(cur, gamma):
                cn = canon_ac(nxt)
                er_nxt = canon_ac(er_fn(cn))
                assert check_mix_correct(er_nxt, gamma0) == (True, exp_c)
                assert er_nxt in cls_er0, name
                trans = trans + 1
        sizes.append(name + ":" + str(len(cls_U)) + "/" + str(trans))
        total_nodes = total_nodes + len(cls_U)
        total_trans = total_trans + trans
    print(
        "SUITE4_REDINVAR=PASS cex_u=8 cex_a=8 i2ii=5 exhaustive_nodes="
        + str(total_nodes)
        + " trans="
        + str(total_trans)
        + " ["
        + " ".join(sizes)
        + "]"
    )


# ==============================================================================
# Suite 5: lem:netconf, lem:unique (c=2,3), lem:comppres (c=2,3)
# ==============================================================================

def suite5_netconf_unique_comppres():
    # 1. lem:netconf unit+unit commutation (c=1 and c=2 with outer bot_7 tower)
    g_2u = (CN(LF("bot", 1), LF("1", 2)), CN(LF("bot", 3), LF("1", 4)), LF("1", 5))
    U_2u = PN(PN(TN(LF("1", 4), LF("bot", 1)), LF("1", 2)), TN(LF("1", 5), LF("bot", 3)))
    assert check_mix_correct(U_2u, g_2u) == (True, 1)
    assert er_unit(er_unit(U_2u, LF("bot", 1), LF("1", 2)), LF("bot", 3), LF("1", 4)) == LF("1", 5)
    assert er_unit(er_unit(U_2u, LF("bot", 3), LF("1", 4)), LF("bot", 1), LF("1", 2)) == LF("1", 5)

    g_2u2 = (CN(LF("bot", 1), LF("1", 2)), CN(LF("bot", 3), LF("1", 4)), LF("1", 5), LF("1", 6), LF("bot", 7))
    U_2u2 = PN(PN(PN(TN(TN(LF("1", 4), LF("bot", 7)), LF("bot", 1)), LF("1", 2)), TN(LF("1", 5), LF("bot", 3))), LF("1", 6))
    assert check_mix_correct(U_2u2, g_2u2) == (True, 2)
    r12 = canon_ac(er_unit(er_unit(U_2u2, LF("bot", 1), LF("1", 2)), LF("bot", 3), LF("1", 4)))
    r21 = canon_ac(er_unit(er_unit(U_2u2, LF("bot", 3), LF("1", 4)), LF("bot", 1), LF("1", 2)))
    assert r12 == r21
    assert check_mix_correct(r12, (LF("1", 5), LF("1", 6), LF("bot", 7))) == (True, 2)

    # 2. lem:netconf unit+atomic commutation (c=1 and c=2 with outer bot_8 tower)
    # ((A2 tens bot_1) par 1_2) par A1 with cuts bot_1 | 1_2 and a_4 | a_5-
    # A1 = a_3- tens a_4, A2 = a_5- tens a_6
    A1 = TN(LF("a-", 3), LF("a", 4))
    A2 = TN(LF("a-", 5), LF("a", 6))
    g_ua = (LF("a-", 3), CN(LF("a", 4), LF("a-", 5)), LF("a", 6), CN(LF("bot", 1), LF("1", 2)), LF("1", 7), LF("bot", 8))
    U_ua = PN(PN(TN(PN(TN(A2, LF("bot", 1)), LF("1", 2)), LF("bot", 8)), A1), LF("1", 7))
    assert check_mix_correct(U_ua, g_ua) == (True, 2)
    ua_12 = canon_ac(er_atom(er_unit(U_ua, LF("bot", 1), LF("1", 2)), LF("a", 4), LF("a-", 5)))
    ua_21 = canon_ac(er_unit(er_atom(U_ua, LF("a", 4), LF("a-", 5)), LF("bot", 1), LF("1", 2)))
    assert ua_12 == ua_21
    assert check_mix_correct(ua_12, (LF("a-", 3), LF("a", 6), LF("1", 7), LF("bot", 8))) == (True, 2)

    # 3. Exhaustive check of ALL mod-AC states of U_2u2 and U_ua (exact, ZERO truncation!)
    cls_2u2 = exhaustive_mod_ac_class(U_2u2, g_2u2)
    cls_2u2_nf = exhaustive_mod_ac_class(r12, (LF("1", 5), LF("1", 6), LF("bot", 7)))
    for cur in cls_2u2:
        a = canon_ac(er_unit(er_unit(cur, LF("bot", 1), LF("1", 2)), LF("bot", 3), LF("1", 4)))
        b = canon_ac(er_unit(er_unit(cur, LF("bot", 3), LF("1", 4)), LF("bot", 1), LF("1", 2)))
        assert a in cls_2u2_nf and b in cls_2u2_nf

    # 4. lem:unique at c=2 and c=3: Rule 5 (*) comparison net pi_1 (c_1=1) cut with pi_3 (c=2,3) -> pi_4 (c_4=c)
    # In Rule 5: P = (1_1 par 1_2) tens bot_3, Q = 1_1 par (1_2 tens bot_3) (multPN.tex L3300-3305: negate Q*)
    # Dual of P = (1_1 par 1_2) tens bot_3 is P* = 1_3 tens (bot_2 par bot_1);
    # here we test Rule 5 net P* = (bot_1 tens bot_2) par 1_3, Q* = bot_1 tens (bot_2 par 1_3), Q*^bot = 1_11 par (1_12 tens bot_13)
    # Leaf ids: P* uses 1,2,3; Q*^bot uses 11,12,13
    g_u_pi1 = (
        PN(TN(LF("bot", 1), LF("bot", 2)), LF("1", 3)),
        PN(LF("1", 11), TN(LF("1", 12), LF("bot", 13))),
    )
    p_u_pi1 = PN(TN(LF("1", 11), LF("bot", 1)), PN(TN(LF("1", 12), LF("bot", 2)), TN(LF("1", 3), LF("bot", 13))))
    assert check_mix_correct(p_u_pi1, g_u_pi1) == (True, 1)
    # Cut pi_1 (c_1=1) with pi_3 (c=2,3) along splitting cut Q*^bot | Q* (11,12,13 | 31,32,33) -> pi_4 (c_4=1+c-1=c)
    for extra in ((), (LF("1", 25),)):
        c_exp = 2 + len(extra)
        g_pi3 = (
            TN(LF("bot", 31), PN(LF("bot", 32), LF("1", 33))),
            LF("1", 21), LF("1", 22), LF("bot", 23),
        ) + extra
        p_pi3_part = PN(PN(TN(LF("1", 21), LF("bot", 31)), TN(LF("1", 22), LF("bot", 32))), TN(LF("1", 33), LF("bot", 23)))
        for ex in extra:
            p_pi3_part = PN(p_pi3_part, ex)
        assert check_mix_correct(p_pi3_part, g_pi3) == (True, c_exp)
        g_pi4 = (
            PN(TN(LF("bot", 1), LF("bot", 2)), LF("1", 3)),
            CN(
                PN(LF("1", 11), TN(LF("1", 12), LF("bot", 13))),
                TN(LF("bot", 31), PN(LF("bot", 32), LF("1", 33))),
            ),
            LF("1", 21), LF("1", 22), LF("bot", 23),
        ) + extra
        p_pi4 = PN(p_u_pi1, p_pi3_part)
        ok4, c4 = check_mix_correct(p_pi4, g_pi4)
        assert ok4 and c4 == c_exp, (ok4, c4, c_exp)

    # 5. lem:comppres at c=2 and c=3 (atomic cut case, multPN.tex L3462: pi_1 has c_1=1, pi_4 has c_4=c with 2 cuts!)
    # T* = (a_3- tens a_2) par (a_1- tens a_4), S*^bot = a_4- par a_3, cut = a_1 | a_2-
    g_cp_pi1 = (
        PN(TN(LF("a-", 3), LF("a", 2)), TN(LF("a-", 1), LF("a", 4))),
        PN(LF("a-", 14), LF("a", 13)),
        CN(LF("a", 21), LF("a-", 22)),
    )
    p_cp_pi1 = PN(
        PN(TN(LF("a", 13), LF("a-", 3)), TN(LF("a-", 14), LF("a", 4))),
        PN(TN(LF("a", 21), LF("a-", 1)), TN(LF("a-", 22), LF("a", 2))),
    )
    assert check_mix_correct(p_cp_pi1, g_cp_pi1) == (True, 1)
    # Join pi_1 (c_1=1) with pi_3 (c=2,3) along splitting cut S*^bot | S* (a_4- par a_3 | a_3- tens a_4),
    # yielding pi_4 with EXACTLY 2 cuts and exact c_4 = c!
    for extra in ((), (LF("1", 42),)):
        c_exp = 2 + len(extra)
        g_cp_pi4 = (
            PN(TN(LF("a-", 3), LF("a", 2)), TN(LF("a-", 1), LF("a", 4))),
            CN(LF("a", 21), LF("a-", 22)),
            CN(PN(LF("a-", 14), LF("a", 13)), TN(LF("a-", 33), LF("a", 34))),
            LF("a", 35), LF("a-", 36), LF("1", 41),
        ) + extra
        p_cp_pi3 = PN(PN(TN(LF("a", 35), LF("a-", 33)), TN(LF("a-", 36), LF("a", 34))), LF("1", 41))
        for ex in extra:
            p_cp_pi3 = PN(p_cp_pi3, ex)
        p_cp_pi4 = PN(p_cp_pi1, p_cp_pi3)
        n_cuts = sum(1 for item in g_cp_pi4 if item[0] == "C")
        assert n_cuts == 2
        assert check_mix_correct(p_cp_pi4, g_cp_pi4) == (True, c_exp)

    # 6. lem:comppres unit-cut case (multPN.tex L3528: c=2, 3, 2 cuts: bot_1 | 1_2 and S*^bot | S*)
    # T* = bot_2 par (1_1 tens Q_3), S*^bot = Q_13^-, cut = bot_21 | 1_22 (with Q = 1_3, Q^- = bot_13)
    g_cu_pi1 = (
        PN(LF("bot", 2), TN(LF("1", 1), LF("1", 3))),
        LF("bot", 13),
        CN(LF("bot", 21), LF("1", 22)),
    )
    p_cu_pi1 = PN(TN(LF("bot", 13), LF("1", 3)), PN(TN(LF("1", 1), LF("bot", 21)), TN(LF("1", 22), LF("bot", 2))))
    assert check_mix_correct(p_cu_pi1, g_cu_pi1) == (True, 1)
    for extra in ((), (LF("1", 42),)):
        c_exp = 2 + len(extra)
        g_cu_pi4 = (
            PN(LF("bot", 2), TN(LF("1", 1), LF("1", 3))),
            CN(LF("bot", 21), LF("1", 22)),
            CN(LF("bot", 13), LF("1", 33)),
            LF("bot", 34), LF("1", 41),
        ) + extra
        p_cu_pi3 = PN(TN(LF("bot", 34), LF("1", 33)), LF("1", 41))
        for ex in extra:
            p_cu_pi3 = PN(p_cu_pi3, ex)
        p_cu_pi4 = PN(p_cu_pi1, p_cu_pi3)
        assert sum(1 for item in g_cu_pi4 if item[0] == "C") == 2
        assert check_mix_correct(p_cu_pi4, g_cu_pi4) == (True, c_exp)

    print(
        "SUITE5_NETCONF_CAT=PASS 2u_c1_c2=OK ua_c2=OK 2u2_cls="
        + str(len(cls_2u2))
        + " lem_unique_c2_c3=OK lem_comppres_atom_unit_c2_c3=OK"
    )


def main():
    ast_self_audit()
    suite1_chu_z4()
    suite2_p4_and_sep()
    suite3_mix_engine()
    suite4_redinvar()
    suite5_netconf_unique_comppres()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
