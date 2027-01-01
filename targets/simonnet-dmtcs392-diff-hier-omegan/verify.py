"""Independent pure-integer verifier for targets/simonnet-dmtcs392-diff-hier-omegan.

Imports strictly ast, signal, sys; uses strictly +, -, * (zero floats,
complex, Decimal, Fraction, /, //, %, divmod, **, pow, round, bitwise/shift
operators, or dynamic execution helpers).

Verifies:
1. Lemma 1 (Hausdorff residue characterization), Lemma 2 (continuous
   pushforward, open restriction, arbitrary W), and self-dual clopen join
   S_xi on finite Alexandrov posets (>= 200 checks).
2. Lemma 3 finite Hessenberg additivity across all 4 Boolean operations on
   non-chain posets (>= 1,000 checks) plus exact polynomial ordinal arithmetic
   below omega^4 ((omega+1)*2 < (omega+1)(+)(omega+1), Lemma 5(2) limit-limit
   sup identity, and Step 2 bound (gamma (+) beta^{(+)m})^{(+)M} < omega^{n-1}).
3. Lemma 4 finite-union collapse operator (>= 80 cases, checking tuple-weight
   inclusion at every step s = 0..t*(m-1)+1 and exact emptiness at t*(m-1)+1).
4. SCC-DAG composition bound m_r <= |P|! + 1 across all 511 compositions for
   |P| = 1..9 (plus exact M_{omega*k} SCC-DAG trace for k = 1..3).
5. Lemma 5 exact product-XOR additivity (36/36 pairs 1 <= a, b <= 6), binary
   J_1 finite truncations (K = 1..4), and deterministic level detector
   (lvl in {0..n}, par, in_first_omega, CNF counters) on truncated ordinal
   words (n = 1..3).
6. Negative controls verifying invalid bounds fail ((omega+1)*2 >= (omega+1)(+)
   (omega+1), naive limit-limit sup, fake rank k-1, fake product-XOR rank
   a+b-1, and fake Lemma 4 bound t*(m-1)).
"""

import ast
import signal
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
    )
    banned_calls = {
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
        "Decimal",
        "Fraction",
    }
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, banned_ops):
            raise AssertionError("Disallowed op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Disallowed call: " + node.func.id)
    if not imports.issubset(allowed_imports):
        raise AssertionError("Disallowed imports: " + str(sorted(imports)))
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(imports))
        + " nodes="
        + str(nodes)
    )


def half_floor(x):
    h = 0
    while h + h + 1 < x:
        h += 1
    return h


def is_odd(x):
    h = half_floor(x)
    return x - (h + h) == 1


def xor_bit(a, b):
    return 0 if a == b else 1


def pow2(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def factorial(n):
    res = 1
    for k in range(2, n + 1):
        res = res * k
    return res


class LfsrRng:
    """Deterministic 31-bit maximal-length LFSR (x^31 + x^28 + 1), pure list ops."""

    def __init__(self, seed_bits):
        self.state = seed_bits[:]

    def next_bit(self):
        nb = xor_bit(self.state[30], self.state[27])
        self.state = [nb] + self.state[:-1]
        return nb

    def rand_below(self, m):
        cap = 1
        nbits = 0
        while cap < m:
            cap = cap + cap
            nbits += 1
        while True:
            val = 0
            place = 1
            for _ in range(nbits):
                if self.next_bit() == 1:
                    val += place
                place = place + place
            if val < m:
                return val


# =========================================================================
# Finite Alexandrov posets:
# leq[x][y] == True iff x <= y.
# Open sets are upsets (if x in U and x <= y then y in U).
# Closed sets are downsets (if y in C and x <= y then x in C).
# cl(S) = {x : exists y in S with x <= y}.
# =========================================================================


def transitive_closure(n, edges):
    leq = [[i == j for j in range(n)] for i in range(n)]
    for u, v in edges:
        leq[u][v] = True
    for k in range(n):
        for i in range(n):
            if leq[i][k]:
                for j in range(n):
                    if leq[k][j]:
                        leq[i][j] = True
    return tuple(tuple(r) for r in leq)


def make_chain(n):
    return transitive_closure(n, [(i, i + 1) for i in range(n - 1)])


def make_antichain(n):
    return transitive_closure(n, [])


def make_diamond():
    # 0 < 1, 0 < 2, 1 < 3, 2 < 3
    return transitive_closure(4, [(0, 1), (0, 2), (1, 3), (2, 3)])


def make_crown():
    # 0,1 < 2,3
    return transitive_closure(4, [(0, 2), (0, 3), (1, 2), (1, 3)])


def make_product_poset(p1, p2):
    n1 = len(p1)
    n2 = len(p2)
    n = n1 * n2
    leq = [[False] * n for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            u = a1 * n2 + a2
            for b1 in range(n1):
                if not p1[a1][b1]:
                    continue
                for b2 in range(n2):
                    if p2[a2][b2]:
                        leq[u][b1 * n2 + b2] = True
    return tuple(tuple(r) for r in leq)


def make_disjoint_sum(p1, p2):
    n1 = len(p1)
    n2 = len(p2)
    n = n1 + n2
    leq = [[False] * n for _ in range(n)]
    for i in range(n1):
        for j in range(n1):
            leq[i][j] = p1[i][j]
    for i in range(n2):
        for j in range(n2):
            leq[n1 + i][n1 + j] = p2[i][j]
    return tuple(tuple(r) for r in leq)


def make_subposet(leq, elems):
    m = len(elems)
    return tuple(
        tuple(leq[elems[i]][elems[j]] for j in range(m)) for i in range(m)
    )


def closure(leq, S):
    n = len(leq)
    out = set()
    for x in range(n):
        row = leq[x]
        for y in S:
            if row[y]:
                out.add(x)
                break
    return frozenset(out)


def is_open(leq, U):
    n = len(leq)
    for x in U:
        row = leq[x]
        for y in range(n):
            if row[y] and y not in U:
                return False
    return True


def relative_H(leq, L, C, k):
    cur = frozenset(C)
    Lset = frozenset(L)
    comp = frozenset(x for x in range(len(leq)) if x not in Lset)
    for _ in range(k):
        c1 = closure(leq, cur.intersection(Lset))
        c2 = closure(leq, cur.intersection(comp))
        cur = c1.intersection(c2)
        if not cur:
            break
    return cur


def hausdorff_F(leq, L, k):
    all_pts = frozenset(range(len(leq)))
    return relative_H(leq, L, all_pts, k)


def build_Dk_witness(leq, L, k):
    """Exact C_eta construction from Lemma 1 (for finite k >= 1)."""
    n = len(leq)
    X = frozenset(range(n))
    Lset = frozenset(L)
    comp = X.difference(Lset)
    k_odd = is_odd(k)
    C = [X]
    for eta in range(k):
        eta_odd = is_odd(eta)
        take_L = (not eta_odd) if (not k_odd) else eta_odd
        src = C[-1].intersection(Lset if take_L else comp)
        C.append(closure(leq, src))
    B = [X.difference(C[eta + 1]) for eta in range(k)]
    return B


def eval_Dk(leq, B, k):
    n = len(leq)
    for eta in range(k):
        assert is_open(leq, B[eta])
        if eta > 0:
            assert B[eta - 1].issubset(B[eta])
    k_odd = is_odd(k)
    out = set()
    for x in range(n):
        eta0 = -1
        for eta in range(k):
            if x in B[eta]:
                eta0 = eta
                break
        if eta0 != -1 and is_odd(eta0) != k_odd:
            out.add(x)
    return frozenset(out)


def check_in_Dk_via_witness(leq, L, k):
    B = build_Dk_witness(leq, L, k)
    return eval_Dk(leq, B, k) == frozenset(L)


def check_lemma1_lemma2_and_selfdual(rng):
    # Build diverse finite Alexandrov posets
    posets = [
        make_chain(1),
        make_chain(2),
        make_chain(3),
        make_chain(4),
        make_chain(5),
        make_chain(6),
        make_antichain(4),
        make_diamond(),
        make_crown(),
        make_product_poset(make_chain(2), make_chain(2)),
    ]
    # Add 24 LFSR-generated DAG posets on 5 vertices
    for _ in range(24):
        n = 5
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.rand_below(3) == 0:
                    edges.append((i, j))
        posets.append(transitive_closure(n, edges))
    # Lemma 1 checks
    checks = 0
    for idx, leq in enumerate(posets):
        n = len(leq)
        X = frozenset(range(n))
        # Test 8 subsets per poset (all if n <= 2)
        if n <= 2:
            masks = list(range(pow2(n)))
        else:
            masks = [0, pow2(n) - 1]
            for _ in range(6):
                masks.append(rng.rand_below(pow2(n)))
        for mask in masks:
            L = frozenset(i for i in range(n) if is_odd(half_floor_pow2(mask, i)))
            comp = X.difference(L)
            for k in range(1, n + 2):
                Fk = hausdorff_F(leq, L, k)
                assert Fk == hausdorff_F(leq, comp, k)
                cond_D = Fk.issubset(comp)
                cond_cD = Fk.issubset(L)
                wit_D = check_in_Dk_via_witness(leq, L, k)
                wit_cD = check_in_Dk_via_witness(leq, comp, k)
                assert wit_D == cond_D
                assert wit_cD == cond_cD
                checks += 1
        # Check forward direction of Lemma 1 on random increasing open chains
        upsets = [
            frozenset(y for y in range(n) if leq[x][y]) for x in range(n)
        ]
        for _ in range(3):
            k = 1 + rng.rand_below(4)
            cur = frozenset()
            B = []
            for _ in range(k):
                if rng.next_bit() == 1:
                    cur = cur.union(upsets[rng.rand_below(n)])
                B.append(cur)
            L = eval_Dk(leq, B, k)
            assert hausdorff_F(leq, L, k).issubset(X.difference(L))
            checks += 1
    assert checks >= 200
    # Self-dual join S_k on chains C_{k+1} (k = 1..6) + negative control on fake rank k-1
    # In Alexandrov order 0 < 1 < ... < k, downsets are closed, so 0 is the limit point.
    for k in range(1, 7):
        chain = make_chain(k + 1)
        # Put x in L_k iff is_odd(x): 0 (closed point) is NOT in L_k, 1 is IN L_k, etc.
        L_k = frozenset(x for x in range(k + 1) if is_odd(x))
        comp_k = frozenset(range(k + 1)).difference(L_k)
        Fk = hausdorff_F(chain, L_k, k)
        assert Fk == frozenset([0])
        assert Fk.issubset(comp_k) and not Fk.issubset(L_k)
        assert hausdorff_F(chain, L_k, k + 1) == frozenset()
        assert check_in_Dk_via_witness(chain, L_k, k)
        assert not check_in_Dk_via_witness(chain, comp_k, k)
        # Negative control: fake rank k - 1 fails for k >= 2 (and F_0 = X not in comp_k for k=1)
        if k >= 2:
            assert not hausdorff_F(chain, L_k, k - 1).issubset(comp_k)
            assert not check_in_Dk_via_witness(chain, L_k, k - 1)
        else:
            assert not hausdorff_F(chain, L_k, 0).issubset(comp_k)
        # Self-dual join S_k = ({0} x L_k) U ({1} x comp_k) on disjoint sum C_{k+1} + C_{k+1}
        sz = k + 1
        sum_poset = make_disjoint_sum(chain, chain)
        S_k = L_k.union(frozenset(sz + x for x in comp_k))
        FS_k = hausdorff_F(sum_poset, S_k, k)
        assert FS_k == frozenset([0, sz])
        sum_comp = frozenset(range(sz + sz)).difference(S_k)
        assert not FS_k.issubset(sum_comp)
        assert not FS_k.issubset(S_k)
        assert not check_in_Dk_via_witness(sum_poset, S_k, k)
        assert not check_in_Dk_via_witness(sum_poset, sum_comp, k)
        assert hausdorff_F(sum_poset, S_k, k + 1) == frozenset()
        assert check_in_Dk_via_witness(sum_poset, S_k, k + 1)
        assert check_in_Dk_via_witness(sum_poset, sum_comp, k + 1)
    # Lemma 2(1,2,3) checks on diamond & crown & random monotone maps
    l2_checks = 0
    for pX in (make_diamond(), make_crown(), make_chain(5)):
        nX = len(pX)
        # Continuous (= monotone) map f: C_4 -> pX
        pY = make_chain(4)
        for _ in range(10):
            # Build monotone map from pY to pX by picking increasing images along chain
            f = [0] * 4
            f[0] = rng.rand_below(nX)
            for t in range(1, 4):
                above = [y for y in range(nX) if pX[f[t - 1]][y]]
                f[t] = above[rng.rand_below(len(above))]
            L = frozenset(x for x in range(nX) if rng.next_bit() == 1)
            f_inv_L = frozenset(t for t in range(4) if f[t] in L)
            for a in range(4):
                img = frozenset(f[t] for t in hausdorff_F(pY, f_inv_L, a))
                assert img.issubset(hausdorff_F(pX, L, a))
                l2_checks += 1
        # Lemma 2(2): W = B cap V (B closed, V open)
        all_X = frozenset(range(nX))
        for _ in range(8):
            seed_b = frozenset(x for x in range(nX) if rng.next_bit() == 1)
            B = closure(pX, seed_b)
            seed_v = frozenset(x for x in range(nX) if rng.next_bit() == 1)
            V = frozenset(
                y for y in range(nX) if any(pX[x][y] for x in seed_v)
            )
            W_list = sorted(B.intersection(V))
            sub_p = make_subposet(pX, W_list)
            L = frozenset(x for x in range(nX) if rng.next_bit() == 1)
            sub_L = frozenset(i for i, x in enumerate(W_list) if x in L)
            for a in range(4):
                lhs = frozenset(
                    W_list[i] for i in hausdorff_F(sub_p, sub_L, a)
                )
                rhs = relative_H(pX, L, B, a).intersection(V)
                assert lhs == rhs
                l2_checks += 1
            # Lemma 2(3): arbitrary W containing B cap V
            W_sup_list = sorted(
                B.intersection(V).union(
                    frozenset(x for x in range(nX) if rng.next_bit() == 1)
                )
            )
            sup_p = make_subposet(pX, W_sup_list)
            sup_L = frozenset(i for i, x in enumerate(W_sup_list) if x in L)
            for a in range(4):
                lhs = relative_H(pX, L, B, a).intersection(V)
                rhs = frozenset(
                    W_sup_list[i] for i in hausdorff_F(sup_p, sup_L, a)
                )
                assert lhs.issubset(rhs)
                l2_checks += 1
    print(
        "LEMMA1_LEMMA2_SELFDUAL_OK lemma1_checks="
        + str(checks)
        + " selfdual_chains=6 lemma2_checks="
        + str(l2_checks)
    )


def half_floor_pow2(mask, i):
    rem = mask
    for _ in range(i):
        rem = half_floor(rem)
    return rem


# =========================================================================
# Exact polynomial ordinal arithmetic below omega^4: (c3, c2, c1, c0)
# representing c3*omega^3 + c2*omega^2 + c1*omega + c0
# =========================================================================


def ord_cmp(a, b):
    for e in range(4):
        if a[e] < b[e]:
            return -1
        if a[e] > b[e]:
            return 1
    return 0


def ord_add(a, b):
    # Standard ordinal addition below omega^4
    top = -1
    for e in range(4):
        if b[e] > 0:
            top = e
            break
    if top == -1:
        return a
    out = list(a)
    # top is index into (c3, c2, c1, c0); lower-exponent indices are > top
    out[top] = a[top] + b[top]
    for e in range(top + 1, 4):
        out[e] = b[e]
    return tuple(out)


def ord_hess(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def ord_hess_mul_nat(a, m):
    return (a[0] * m, a[1] * m, a[2] * m, a[3] * m)


def ord_mul_nat(a, m):
    out = (0, 0, 0, 0)
    for _ in range(m):
        out = ord_add(out, a)
    return out


def ord_lt_omega_pow(a, p):
    # True iff a < omega^p for p in {1, 2, 3, 4}
    for idx in range(4 - p):
        if a[idx] > 0:
            return False
    return True


def check_lemma3_and_ordinals(rng):
    # 1. Finite Hessenberg additivity on non-chain posets (>= 1,000 checks)
    posets = [
        make_diamond(),
        make_crown(),
        make_product_poset(make_chain(2), make_chain(2)),
        make_product_poset(make_chain(2), make_chain(3)),
    ]
    for _ in range(8):
        n = 5
        edges = [
            (i, j)
            for i in range(n)
            for j in range(i + 1, n)
            if rng.rand_below(2) == 0
        ]
        posets.append(transitive_closure(n, edges))
    l3_checks = 0
    for leq in posets:
        n = len(leq)
        X = frozenset(range(n))
        for _ in range(10):
            S1 = frozenset(x for x in range(n) if rng.next_bit() == 1)
            S2 = frozenset(x for x in range(n) if rng.next_bit() == 1)
            ops = [
                S1.intersection(S2),
                S1.union(S2),
                S1.difference(S2),
                S1.symmetric_difference(S2),
            ]
            for a in range(4):
                Fa = hausdorff_F(leq, S1, a)
                for b in range(4):
                    Fb = hausdorff_F(leq, S2, b)
                    rhs = Fa.union(Fb)
                    for T in ops:
                        assert hausdorff_F(leq, T, a + b).issubset(rhs)
                        l3_checks += 1
    assert l3_checks >= 1000
    # Negative control: F_{max(a,b)}(S1 xor S2) is NOT contained in F_a(S1) U F_b(S2)
    c3 = make_chain(3)
    p3 = make_product_poset(c3, c3)
    # S1: parity of first coord (rank 2), S2: parity of second coord (rank 2)
    s1 = frozenset(x * 3 + y for x in range(3) for y in range(3) if is_odd(x))
    s2 = frozenset(x * 3 + y for x in range(3) for y in range(3) if is_odd(y))
    sx = s1.symmetric_difference(s2)
    assert not hausdorff_F(p3, sx, 2).issubset(
        hausdorff_F(p3, s1, 2).union(hausdorff_F(p3, s2, 2))
    )
    # 2. Exact polynomial ordinal arithmetic below omega^4
    w = (0, 0, 1, 0)
    w2 = (0, 1, 0, 0)
    w3 = (1, 0, 0, 0)
    wp1 = (0, 0, 1, 1)
    lhs_bad = ord_mul_nat(wp1, 2)
    rhs_hess = ord_hess(wp1, wp1)
    assert lhs_bad == (0, 0, 2, 1)
    assert rhs_hess == (0, 0, 2, 2)
    assert ord_cmp(lhs_bad, rhs_hess) == -1
    # Negative control: (omega+1)*2 >= (omega+1)(+)(omega+1) is FALSE
    assert not (ord_cmp(lhs_bad, rhs_hess) >= 0)
    # Basic Hessenberg axioms on sample triples
    samples = [
        (0, 0, 0, 0),
        (0, 0, 0, 3),
        w,
        wp1,
        (0, 0, 2, 5),
        w2,
        (0, 1, 3, 2),
        w3,
    ]
    for x in samples:
        assert ord_hess(x, (0, 0, 0, 0)) == x
        for y in samples:
            assert ord_hess(x, y) == ord_hess(y, x)
            if ord_lt_omega_pow(x, 2) and ord_lt_omega_pow(y, 2):
                assert ord_lt_omega_pow(ord_hess(x, y), 2)
            if ord_lt_omega_pow(x, 3) and ord_lt_omega_pow(y, 3):
                assert ord_lt_omega_pow(ord_hess(x, y), 3)
            for z in samples[:4]:
                assert ord_hess(ord_hess(x, y), z) == ord_hess(
                    x, ord_hess(y, z)
                )
    # Lemma 5(2) limit-limit sup identity verification (negative control on naive sup)
    # Naive sup_{a'<w, b'<w}(a'(+)b') has only finite ordinals, hence <= w < 2w = w(+)w
    ww = ord_hess(w, w)
    assert ww == (0, 0, 2, 0)
    naive_bound = w
    for ap in range(20):
        for bp in range(20):
            s = ord_hess((0, 0, 0, ap), (0, 0, 0, bp))
            assert ord_cmp(s, naive_bound) == -1
    assert ord_cmp(naive_bound, ww) == -1
    # Corrected sup: for any limit pair (alpha, beta) and any theta < alpha (+) beta,
    # find alpha' < alpha or beta' < beta with theta <= alpha'(+)beta or alpha(+)beta'.
    lim_pairs = [
        (w, w),
        (w, w2),
        (w2, w2),
        ((0, 1, 1, 0), w3),
        ((0, 2, 3, 0), (0, 1, 2, 0)),
    ]
    def predecessors_sample(lim):
        # Returns cofinal sample up to coefficient cap 12
        out = []
        # Find smallest nonzero exponent index
        idx = 3
        while idx >= 0 and lim[idx] == 0:
            idx -= 1
        assert idx >= 0 and idx < 3
        base = list(lim)
        base[idx] -= 1
        for k in range(13):
            cur = base[:]
            cur[idx + 1] = k
            out.append(tuple(cur))
        return out
    for a, b in lim_pairs:
        ab = ord_hess(a, b)
        # Check every element in corrected union is strictly < a (+) b
        pa = predecessors_sample(a)
        pb = predecessors_sample(b)
        for ap in pa:
            assert ord_cmp(ord_hess(ap, b), ab) == -1
        for bp in pb:
            assert ord_cmp(ord_hess(a, bp), ab) == -1
        # Check cofinality: pick elements strictly below ab (at smallest exponent of ab)
        idx = 3
        while idx >= 0 and ab[idx] == 0:
            idx -= 1
        for k in range(10):
            theta = list(ab)
            theta[idx] -= 1
            theta[idx + 1] = k
            theta = tuple(theta)
            ok = any(ord_cmp(theta, ord_hess(ap, b)) <= 0 for ap in pa) or any(
                ord_cmp(theta, ord_hess(a, bp)) <= 0 for bp in pb
            )
            assert ok
    # Step 2 bound: for n in {2,3,4}, beta, gamma < omega^{n-1}, m >= 1, M >= 1,
    # (gamma (+) beta^{(+)m})^{(+)M} < omega^{n-1}, and beta*m < beta^{(+)m} for wp1, m=2.
    for n in (2, 3, 4):
        p = n - 1
        test_ords = [o for o in samples if ord_cmp(o, (0, 0, 0, 0)) > 0 and ord_lt_omega_pow(o, p)]
        for beta in test_ords:
            for gamma in test_ords:
                for m in (1, 2, 5):
                    beta1 = ord_hess_mul_nat(beta, m)
                    assert ord_lt_omega_pow(beta1, p)
                    for M in (1, 3):
                        xi = ord_hess_mul_nat(ord_hess(gamma, beta1), M)
                        assert ord_lt_omega_pow(xi, p)
    print(
        "LEMMA3_AND_ORDINALS_OK l3_checks="
        + str(l3_checks)
        + " lim_pairs="
        + str(len(lim_pairs))
    )


def enumerate_tuples_sum(t, m, s):
    if t == 1:
        if 0 <= s <= m:
            yield (s,)
        return
    upper = m if m < s else s
    for a in range(upper + 1):
        for rest in enumerate_tuples_sum(t - 1, m, s - a):
            yield (a,) + rest


def check_lemma4(rng):
    posets = [
        make_chain(4),
        make_chain(5),
        make_diamond(),
        make_crown(),
        make_product_poset(make_chain(2), make_chain(2)),
    ]
    for _ in range(10):
        edges = [
            (i, j)
            for i in range(5)
            for j in range(i + 1, 5)
            if rng.rand_below(2) == 0
        ]
        posets.append(transitive_closure(5, edges))
    cases = 0
    for leq in posets:
        n = len(leq)
        Z = frozenset(range(n))
        for mu in (1, 2):
            for t in (1, 2, 3):
                for m in (1, 2, 3):
                    if t * (m - 1) + 1 > 6:
                        continue
                    # Collect valid L_j with F_{mu*m}(L_j) = empty
                    Ls = []
                    for _ in range(t):
                        while True:
                            L = frozenset(
                                x for x in range(n) if rng.next_bit() == 1
                            )
                            if not hausdorff_F(leq, L, mu * m):
                                Ls.append(L)
                                break
                    # Compute B_s and check tuple-weight inclusion
                    K = [
                        [hausdorff_F(leq, Ls[j], mu * a) for a in range(m + 1)]
                        for j in range(t)
                    ]
                    B = Z
                    stop_s = t * (m - 1) + 1
                    for s in range(stop_s + 1):
                        union_K = set()
                        for tup in enumerate_tuples_sum(t, m, s):
                            inter = set(Z)
                            for j in range(t):
                                inter.intersection_update(K[j][tup[j]])
                                if not inter:
                                    break
                            union_K.update(inter)
                        assert B.issubset(union_K)
                        if s < stop_s:
                            nb = set()
                            for j in range(t):
                                nb.update(relative_H(leq, Ls[j], B, mu))
                            B = frozenset(nb)
                    assert B == frozenset()
                    cases += 1
    # Explicit negative control: t=2, m=2, mu=1 on C_2 x C_2 has B_2={0} != empty (only B_3 == empty)
    p22 = make_product_poset(make_chain(2), make_chain(2))
    # states: 0=(0,0), 1=(0,1), 2=(1,0), 3=(1,1)
    L1 = frozenset([1, 3])  # F_1(L1)={0,2}, F_2(L1)=empty
    L2 = frozenset([2, 3])  # F_1(L2)={0,1}, F_2(L2)=empty
    assert not hausdorff_F(p22, L1, 2) and not hausdorff_F(p22, L2, 2)
    B0 = frozenset([0, 1, 2, 3])
    B1 = relative_H(p22, L1, B0, 1).union(relative_H(p22, L2, B0, 1))
    B2 = relative_H(p22, L1, B1, 1).union(relative_H(p22, L2, B1, 1))
    B3 = relative_H(p22, L1, B2, 1).union(relative_H(p22, L2, B2, 1))
    assert B2 == frozenset([0]) and len(B3) == 0
    assert cases >= 80
    print("LEMMA4_COLLAPSE_OK cases=" + str(cases) + " neg_ctrl_t2_m2_B2_nonempty=True")


def all_compositions(n):
    if n == 0:
        yield ()
        return
    for first in range(1, n + 1):
        for rest in all_compositions(n - first):
            yield (first,) + rest


def scc_m_trace(comp):
    m = 1
    T = comp[0]
    trace = [m]
    assert m - 1 <= factorial(T)
    for c in comp[1:]:
        M = T * (m - 1) + 1
        m = M + 1
        T += c
        assert m - 1 <= factorial(T)
        trace.append(m)
    return trace


def check_scc_dag_bound():
    total_comps = 0
    max_m_p9 = 0
    for p in range(1, 10):
        cnt = 0
        fp = factorial(p)
        for comp in all_compositions(p):
            trace = scc_m_trace(comp)
            mr = trace[-1]
            assert mr <= fp + 1
            if p == 9 and mr > max_m_p9:
                max_m_p9 = mr
            cnt += 1
        assert cnt == pow2(p - 1)
        total_comps += cnt
    assert total_comps == 511
    assert max_m_p9 == 69282
    # Trace exact SCC condensation of M_{omega*k} (k = 1..3):
    # terminal sink (size 1) followed by k 2-state parity phases -> (1, 2, ..., 2)
    # and also 2-sink variant (2, 2, ..., 2)
    traces = []
    for k in (1, 2, 3):
        comp_1sink = (1,) + (2,) * k
        tr = scc_m_trace(comp_1sink)
        assert tr[-1] <= factorial(1 + k + k) + 1
        traces.append("k=" + str(k) + ":" + str(tr))
    print(
        "SCC_DAG_BOUND_OK compositions="
        + str(total_comps)
        + " max_m_at_P9="
        + str(max_m_p9)
        + "<=9!+1="
        + str(factorial(9) + 1)
        + " M_wk_traces="
        + ",".join(traces)
    )


def check_lemma5_and_j1():
    # 1. Exact product-XOR additivity on all 36 pairs 1 <= a, b <= 6
    pairs_ok = 0
    for a in range(1, 7):
        ca = make_chain(a + 1)
        A = frozenset(x for x in range(a + 1) if is_odd(x))
        assert hausdorff_F(ca, A, a) == frozenset([0])
        assert hausdorff_F(ca, A, a + 1) == frozenset()
        for b in range(1, 7):
            cb = make_chain(b + 1)
            B = frozenset(y for y in range(b + 1) if is_odd(y))
            assert hausdorff_F(cb, B, b) == frozenset([0])
            assert hausdorff_F(cb, B, b + 1) == frozenset()
            prod = make_product_poset(ca, cb)
            na = a + 1
            nb = b + 1
            xor_set = frozenset(
                x * nb + y
                for x in range(na)
                for y in range(nb)
                if xor_bit(1 if x in A else 0, 1 if y in B else 0) == 1
            )
            assert hausdorff_F(prod, xor_set, a + b) == frozenset([0])
            assert hausdorff_F(prod, xor_set, a + b + 1) == frozenset()
            # Negative control: fake rank a+b-1 fails!
            all_prod = frozenset(range(na * nb))
            assert not hausdorff_F(prod, xor_set, a + b - 1).issubset(
                all_prod.difference(xor_set)
            )
            # Check Lemma 5(1) open witness C_theta directly on small pairs
            if a <= 3 and b <= 3:
                wA = build_Dk_witness(ca, A, a) + [frozenset(range(na))]
                wB = build_Dk_witness(cb, B, b) + [frozenset(range(nb))]
                C = []
                for theta in range(a + b):
                    ct = set()
                    for eta in range(a + 1):
                        for zeta in range(b + 1):
                            if eta + zeta <= theta:
                                for x in wA[eta]:
                                    for y in wB[zeta]:
                                        ct.add(x * nb + y)
                    C.append(frozenset(ct))
                assert eval_Dk(prod, C, a + b) == xor_set
            pairs_ok += 1
    assert pairs_ok == 36
    # 2. Binary J_1 finite truncations K = 1..4
    # Truncation has K blocks; each block i has (e_i, s_i) in {0, 1}^2.
    # Product specialization order: coordinatewise <=.
    j1_ranks = []
    for K in range(1, 5):
        n_bits = K + K
        num_states = pow2(n_bits)
        # Decode each state into list of 2K bits (e_0, s_0, e_1, s_1, ...)
        vecs = []
        for st in range(num_states):
            v = [0] * n_bits
            rem = st
            for pos in range(n_bits):
                h = half_floor(rem)
                v[pos] = rem - (h + h)
                rem = h
            vecs.append(tuple(v))
        # Build poset leq
        leq = tuple(
            tuple(
                all(vecs[u][p] <= vecs[v][p] for p in range(n_bits))
                for v in range(num_states)
            )
            for u in range(num_states)
        )
        # J_1^{(K)}: k* = min{i : s_i == 1} < K, and XOR_{i < k*} e_i == 1
        J1 = set()
        for st in range(num_states):
            v = vecs[st]
            kstar = -1
            for i in range(K):
                if v[i + i + 1] == 1:
                    kstar = i
                    break
            if kstar != -1:
                acc = 0
                for i in range(kstar):
                    acc = xor_bit(acc, v[i + i])
                if acc == 1:
                    J1.add(st)
        J1 = frozenset(J1)
        all_st = frozenset(range(num_states))
        comp = all_st.difference(J1)
        # Find exact minimal d >= 0 with F_{d+1}(J1) == empty
        # Note: for K=1, J1 is empty (rank 0); for K=2..4, expect 2, 4, 6.
        if K == 1:
            assert len(J1) == 0
            j1_ranks.append(0)
        else:
            d = 0
            while hausdorff_F(leq, J1, d + 1):
                d += 1
            assert d == K + K - 2
            fd = hausdorff_F(leq, J1, d)
            assert 0 in fd
            assert fd.issubset(comp)
            assert not fd.issubset(J1)
            j1_ranks.append(d)
    assert j1_ranks == [0, 2, 4, 6]
    print(
        "LEMMA5_AND_J1_OK xor_pairs="
        + str(pairs_ok)
        + " J1_ranks_K1_4="
        + str(j1_ranks)
    )


def check_level_detector():
    # Simulate deterministic level detector (lvl in {0..n}, par, in_first_omega,
    # and CNF counters) on truncated ordinal words of length B^n (B = 3, n = 1..3).
    # Enumerate positions alpha in 0..B^n in exact order with base-B CNF digits.
    B = 3
    for n in (1, 2, 3):
        total = 1
        for _ in range(n):
            total = total * B
        lvl = 0
        par = 0
        in_first_omega = 1
        # Track set of lvl values seen strictly since last limit of level >= e
        # Here we simulate an exact stack of Inf sets per open limit level:
        # at any successor transition, lvl becomes 0 and joins all active Inf sets;
        # at any limit transition, new lvl = 1 + max(active Inf at that limit).
        # Using a stack of sets indexed by depth of pending block closures (recursive emit).
        # Exact CNF target counter check for sample target alpha_t = (B-1, ..., 1) truncated
        cap = [B - 1] * n
        cnt = [0] * n
        checked = 0
        # Build list of (digits, true_lvl) for 0..B^n
        def walk_block(level, prefix_digits, active_infs):
            nonlocal lvl, par, in_first_omega, checked
            if level == 0:
                # We are at a leaf ordinal position alpha < B^n
                # True trailing zeros count = number of trailing 0 digits (n if all 0, else 0..n-1)
                if all(d == 0 for d in prefix_digits):
                    true_lvl = 0
                    true_par = 0
                else:
                    # Wait: alpha has digits (d_{n-1}, ..., d_0); trailing zero count = true_lvl
                    tz = 0
                    for idx in range(n - 1, -1, -1):
                        if prefix_digits[idx] == 0:
                            tz += 1
                        else:
                            break
                    true_lvl = tz
                    true_par = 1 if is_odd(prefix_digits[n - 1]) else 0
                assert lvl == true_lvl
                assert par == true_par
                # Check in_first_omega for outer block (level n-1 when n >= 2)
                if n >= 2:
                    # In current omega^{n-1}-block, digits[1:] < B iff digits[1:-1] all 0
                    expected_ifo = 1 if all(d == 0 for d in prefix_digits[1:-1]) else 0
                    assert in_first_omega == expected_ifo
                # Check CNF counter matches exact prefix_digits
                assert tuple(cnt) == tuple(prefix_digits)
                checked += 1
                # Take successor transition: lvl := 0, par flips, increment c_0.
                # The entry boundary state (at alpha = ...0) is visited once, not cofinally;
                # only the post-step state (lvl = 0) belongs to cofinal Inf sets.
                lvl = 0
                par = 1 - par
                for s in active_infs:
                    s.add(lvl)
                if cnt[n - 1] <= cap[n - 1]:
                    cnt[n - 1] += 1
                return
            # Sub-block of size B^level: B children of size B^(level-1)
            local_inf = set()
            active_infs.append(local_inf)
            for d in range(B):
                walk_block(level - 1, prefix_digits + [d], active_infs)
                # In the true ordinal, limits of exponent (level - 1) occur cofinally
                # strictly before the limit of exponent `level` (for d = 0..B-2); at d = B-1,
                # the boundary IS the higher limit `level` itself.
                if d < B - 1 and level - 1 >= 1:
                    local_inf.add(level - 1)
            active_infs.pop()
            # Emit limit transition closing this block of level `level`:
            # lvl := 1 + max(local_inf)
            mx = -1
            for v in local_inf:
                if v > mx:
                    mx = v
            new_lvl = 1 + mx
            assert new_lvl == level
            lvl = new_lvl
            par = 0
            if 1 <= lvl < n - 1:
                in_first_omega = 0
            elif lvl == n - 1:
                in_first_omega = 1
            # Update CNF counters for arriving at position of level e = new_lvl < n
            if lvl < n:
                idx = n - 1 - lvl
                if cnt[idx] <= cap[idx]:
                    cnt[idx] += 1
                for j in range(idx + 1, n):
                    cnt[j] = 0
        # Wait: check exact arrival invariant on a leaf preceded by a limit!
        # Notice above, after finishing a child block with d < B-1, local_inf updates
        # parent Inf sets, so at the next leaf alpha = ... (d+1) 0..0, lvl == level-1,
        # par == 0, and cnt == prefix_digits! Let's run it!
        walk_block(n, [], [])
        # At the very end (alpha = B^n), lvl must equal n uniquely!
        assert lvl == n
        assert checked == total
    print("LEVEL_DETECTOR_AND_CNF_OK B=3 n=1..3 positions=3,9,27")


def main():
    signal.alarm(30)
    self_audit()
    seed = [1 if is_odd(k * k + 5 * k + 1) else 0 for k in range(31)]
    rng = LfsrRng(seed)
    check_lemma1_lemma2_and_selfdual(rng)
    check_lemma3_and_ordinals(rng)
    check_lemma4(rng)
    check_scc_dag_bound()
    check_lemma5_and_j1()
    check_level_detector()
    print("ALL_SIMONNET_OMEGAN_CHECKS_PASSED")


if __name__ == "__main__":
    main()
